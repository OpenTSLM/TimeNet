from collections.abc import Iterable
from pathlib import Path

import numpy as np
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask, Split, TimeInterval
from timenet.types.text import read_value
from timenet_connectors.datasets.uci.pamap2.connector import Pamap2Connector
from timenet_connectors.datasets.uci.pamap2.source_files import SourceFile


REAL_SAMPLE = Path(__file__).parent / "fixtures" / "Protocol" / "subject101.dat"
"""Rows 52,961 to 53,660 of ``Protocol/subject101.dat`` in the release. The person gets up from a chair in this
time, so that all three motion units turn."""


def write_file(  # ruff: ignore[too-many-arguments]
    root: Path,
    name: str,
    activity_ids: Iterable[int],
    *,
    first_time: float = 5.64,
    missing: Iterable[tuple[int, int]] = (),
    heart_rate_row: int = 0,
) -> SourceFile:
    """Write a file in the format of the release. The value of a motion reading is its column number and its row.

    Args:
        root: The folder of the release.
        name: The folder and file name.
        activity_ids: The activity of each row.
        first_time: The time stamp of the first row in seconds.
        missing: Rows and columns, both from 0, that have ``NaN`` instead of a motion reading.
        heart_rate_row: The only row that has a heart rate, which is 97.
    """
    absent = set(missing)
    lines = []
    for row, activity_id in enumerate(activity_ids):
        motion = ["NaN" if (row, column) in absent else f"{column}.{row:04d}" for column in range(3, 54)]
        heart_rate = "97" if row == heart_rate_row else "NaN"
        lines.append(" ".join([f"{first_time + row / 100:.2f}", str(activity_id), heart_rate, *motion]))
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")
    return SourceFile.from_path(path)


def convert(*files: SourceFile) -> TimeFDataset:
    return Pamap2Connector().convert(list(files))


def tasks_of(dataset: TimeFDataset) -> list[ClassificationTask]:
    return [task for task in dataset.iter_tasks() if isinstance(task, ClassificationTask)]


def read_sensor(record: Record, sensor: str) -> np.ndarray:
    """Return the x, y and z values of a sensor as columns."""
    signals = {signal.name: signal for signal in record.walk_signals()}
    return np.column_stack([signals[f"{sensor}_{axis}"].to_numpy() for axis in "xyz"])


def angle_between(first: np.ndarray, second: np.ndarray) -> float:
    cosine = first @ second / np.linalg.norm(first) / np.linalg.norm(second)
    return float(np.degrees(np.arccos(cosine)))


@pytest.fixture(scope="module")
def chest() -> Record:
    return convert(SourceFile.from_path(REAL_SAMPLE)).records[1]


def test_both_accelerometers_measure_the_same_acceleration_on_each_axis(chest):
    wide, narrow = (read_sensor(chest, sensor) for sensor in ("accelerometer_16g", "accelerometer_6g"))

    np.testing.assert_allclose(np.median(narrow - wide, axis=0), 0, atol=0.7)
    assert np.median(np.linalg.norm(wide, axis=1)) == pytest.approx(9.81, abs=0.4)


@pytest.mark.parametrize("sensor", ["accelerometer_16g", "accelerometer_6g", "magnetometer"])
def test_gyroscope_explains_how_gravity_and_the_magnetic_field_turn(chest, sensor):
    # Gravity and the magnetic field are fixed in the room, so in the axes of the unit they turn against its rotation.
    # A column that is shifted by one, or two axes that are swapped, make the prediction miss by more than 20 degrees.
    # The other units have the same order of columns.
    seen = read_sensor(chest, sensor)[100:600]
    rotation_rates = read_sensor(chest, "gyroscope")[110:590]
    start, end = seen[:20].mean(axis=0), seen[-20:].mean(axis=0)
    predicted = start.copy()
    for rotation_rate in rotation_rates:
        predicted += np.cross(predicted, rotation_rate) / 100

    assert angle_between(start, end) > 25
    assert angle_between(predicted, end) < 13


def test_each_unit_reads_its_own_columns_of_the_source(tmp_path):
    file = write_file(tmp_path, "Protocol/subject102.dat", [1])
    # readme.pdf counts from 1 and gives the hand the columns 4 to 20, the chest 21 to 37 and the ankle 38 to 54.
    first_columns = {"wrist": 3, "chest": 20, "ankle": 37}
    sensors = ("accelerometer_16g", "accelerometer_6g", "gyroscope", "magnetometer")
    names = ["temperature", *(f"{sensor}_{axis}" for sensor in sensors for axis in "xyz")]

    for record in convert(file).records[:3]:
        [placement] = [str(read_value(note.value)) for note in record.annotations if note.key == "placement"]
        [first] = [column for word, column in first_columns.items() if word in placement]
        assert {signal.name: signal.to_arrow().to_pylist() for signal in record.walk_signals()} == {
            name: [float(first + position)] for position, name in enumerate(names)
        }


def test_values_keep_the_digits_the_gaps_and_the_times_of_the_source(tmp_path):
    file = write_file(tmp_path, "Protocol/subject102.dat", [0, 1, 1], missing=[(1, 20), (1, 21)], heart_rate_row=2)
    hand, chest, ankle, heart = convert(file).records

    signals = {signal.name: signal for signal in chest.walk_signals()}
    assert signals["temperature"].to_arrow().to_pylist() == [20.0, None, 20.0002]
    assert signals["accelerometer_16g_x"].to_arrow().to_pylist() == [21.0, None, 21.0002]
    assert signals["magnetometer_z"].to_arrow().to_pylist() == [32.0, 32.0001, 32.0002]
    assert len(signals) == 13
    assert {record.start_time for record in (hand, chest, ankle, heart)} == {chest.start_time}
    assert signals["temperature"].span_us == (5_640_000, 5_670_000)
    [heart_rate] = heart.walk_signals()
    assert heart_rate.to_arrow().to_pylist() == [97]
    assert heart_rate.time_offsets_us().tolist() == [5_660_000]


def test_windows_fill_each_labelled_stretch_and_show_one_motion_unit_without_its_temperature(tmp_path):
    # 1,250 rows of lying hold two windows, 599 rows of sitting hold none, and 600 rows of rope jumping hold one.
    file = write_file(tmp_path, "Protocol/subject101.dat", [0] * 10 + [1] * 1250 + [2] * 599 + [24] * 600)
    dataset = convert(file)

    windows = []
    for task in tasks_of(dataset):
        assert isinstance(task.scope, TimeInterval)
        names = [signal.name for signal in task.scope.time_series or ()]
        assert len(names) == 12
        assert "temperature" not in names
        placement = read_value(task.input_annotations[0].value)
        start_row = (task.scope.start_us - 5_640_000) // 10_000
        assert task.scope.exclusive_end - task.scope.start_us == 6_000_000
        windows.append((placement, start_row, [read_value(target) for target in task.targets or ()]))
    expected = [(10, ["lying"]), (610, ["lying"]), (1859, ["rope jumping"])]
    placements = ["over the wrist of the dominant arm", "on the chest", "on the ankle of the dominant side"]
    assert windows == [(placement, *window) for placement in placements for window in expected]


def test_participant_decides_the_split_of_both_sessions(tmp_path):
    names = {
        "Optional/subject106.dat": Split.TEST,
        "Protocol/subject101.dat": Split.TRAIN,
        "Protocol/subject102.dat": Split.VALIDATION,
        "Protocol/subject106.dat": Split.TEST,
        "Protocol/subject109.dat": Split.TEST,
    }
    dataset = convert(*(write_file(tmp_path, name, [4] * 600) for name in names))

    assert {task.inputs[0].metadata["file"]: task.split for task in tasks_of(dataset)} == names


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (("5.65 1 ", "5.66 1 "), "row 2: the time stamp 5.66 does not follow"),
        (("5.65 1 ", "NaN 1 "), "row 2: the time stamp nan does not follow"),
        (("5.65 1 ", "5.65 8 "), "row 2: unknown activity ID 8"),
        (("5.65 1 NaN ", "5.65 1 "), "Expected 54 columns, got 53"),
        ((" 30.0001 ", " 30.OO01 "), "invalid value '30.OO01'"),
        ((" 30.0001 ", " inf "), "a reading of chest_magnetometer_x is not a finite number"),
        ((" 30.0001 ", " nan "), "a reading of chest_magnetometer_x is not a finite number"),
    ],
    ids=["skipped-row", "no-time-stamp", "unknown-activity", "short-row", "not-a-number", "infinite", "lowercase-nan"],
)
def test_source_that_breaks_an_assumption_is_rejected(tmp_path, change, message):
    file = write_file(tmp_path, "Protocol/subject102.dat", [1, 1, 1])
    content = file.path.read_text()
    assert change[0] in content
    file.path.write_text(content.replace(*change))

    with pytest.raises(TimeNetConnectorError, match=message):
        convert(file)
