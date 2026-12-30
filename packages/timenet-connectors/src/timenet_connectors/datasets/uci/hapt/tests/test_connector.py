from collections.abc import Sequence
from pathlib import Path

import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask, Split, TimeInterval
from timenet.types.text import read_value
from timenet_connectors.datasets.uci.hapt.connector import HAPTConnector


# The first rows of acc_exp01_user01.txt and gyro_exp01_user01.txt.
ACCELERATION = "0.9180555898766518 -0.1124999994242935 0.5097222514293852"
ROTATION = "-0.05497787147760391 -0.06963863968849182 -0.03084869496524334"

WALKING, SITTING, STANDING, STAND_TO_SIT, STAND_TO_LIE = 1, 4, 5, 7, 11


def write_experiment(
    raw_data: Path,
    name: str,
    labels: Sequence[tuple[int, int, int]],
    *,
    acceleration: Sequence[str] | None = None,
    n_samples: int = 1000,
) -> None:
    """Write the two sensor files of an experiment, and add its rows of code, first and last sample to the labels."""
    number, user = int(name[3:5]), int(name[-2:])
    rows = [ACCELERATION] * n_samples if acceleration is None else acceleration
    (raw_data / f"acc_{name}.txt").write_text("".join(f"{row}\n" for row in rows))
    (raw_data / f"gyro_{name}.txt").write_text(f"{ROTATION}\n" * n_samples)
    with (raw_data / "labels.txt").open("a") as file:
        file.writelines(f"{number} {user} {code} {first} {last}\n" for code, first, last in labels)


def convert(raw_data: Path) -> TimeFDataset:
    return HAPTConnector().convert(raw_data)


def samples(span: object) -> tuple[int, int]:
    """Return the index of the first sample and of the sample after the last one."""
    assert isinstance(span, TimeInterval)
    return span.start_us // 20_000, span.exclusive_end // 20_000


def activities(record: Record) -> list[tuple[object, tuple[int, int]]]:
    return [
        (read_value(annotation.value), samples(annotation.span))
        for annotation in record.annotations
        if annotation.key == "activity"
    ]


def test_signals_keep_the_columns_and_digits_of_the_source(tmp_path):
    write_experiment(
        tmp_path,
        "exp01_user01",
        [(STANDING, 1, 2)],
        acceleration=[ACCELERATION, "0.1 0.2 -2.009722276169204"],
        n_samples=2,
    )
    signals = {signal.name: signal for signal in convert(tmp_path).records[0].walk_signals()}

    assert {name: signal.to_arrow().to_pylist() for name, signal in signals.items()} == {
        "accelerometer_x": [0.9180555898766518, 0.1],
        "accelerometer_y": [-0.1124999994242935, 0.2],
        "accelerometer_z": [0.5097222514293852, -2.009722276169204],
        "gyroscope_x": [-0.05497787147760391] * 2,
        "gyroscope_y": [-0.06963863968849182] * 2,
        "gyroscope_z": [-0.03084869496524334] * 2,
    }
    assert signals["gyroscope_x"].span_us == (0, 40_000)


def test_labels_count_samples_from_one_and_include_the_last(tmp_path):
    write_experiment(tmp_path, "exp01_user01", [(STANDING, 250, 700), (STAND_TO_SIT, 701, 860), (SITTING, 861, 1000)])
    record = convert(tmp_path).records[0]

    assert activities(record) == [
        ("standing", (249, 700)),
        ("stand-to-sit", (700, 860)),
        ("sitting", (860, 1000)),
    ]


def test_windows_cover_whole_six_seconds_of_activities_only(tmp_path):
    # The transition is longer than a window. The first walk ends one sample before its second window is full.
    write_experiment(
        tmp_path, "exp01_user01", [(STAND_TO_LIE, 1, 350), (WALKING, 401, 999), (WALKING, 1101, 1700)], n_samples=1700
    )
    tasks = [task for task in convert(tmp_path).tasks if isinstance(task, ClassificationTask)]

    assert [samples(task.scope) for task in tasks] == [(400, 700), (1100, 1400), (1400, 1700)]
    assert [[read_value(target) for target in task.targets or ()] for task in tasks] == [["walking"]] * 3
    assert [annotation.key for annotation in tasks[0].input_annotations] == ["placement", *["description"] * 6]


def test_person_decides_the_split(tmp_path):
    splits = {
        "exp01_user01": Split.TRAIN,
        "exp02_user02": Split.TEST,
        "exp03_user07": Split.VALIDATION,
        "exp04_user02": Split.TEST,
    }
    for name in splits:
        write_experiment(tmp_path, name, [(STANDING, 1, 300)])

    assert {task.inputs[0].metadata["experiment"]: task.split for task in convert(tmp_path).tasks} == splits


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (
            "gyro_exp02_user02.txt",
            "gyro_exp02_user03.txt",
            "only one of the two sensor files exists for exp02_user02, exp02",
        ),
        ("exp02_user02", "exp01_user02", "exp01_user02: experiment 1 also has files of user 1"),
    ],
    ids=["file-without-partner", "same-experiment-number"],
)
def test_experiments_need_their_own_number_and_both_sensor_files(tmp_path, old, new, message):
    for name in ("exp01_user01", "exp02_user02"):
        write_experiment(tmp_path, name, [(STANDING, 1, 300)])
    for path in tmp_path.glob("*.txt"):
        path.rename(tmp_path / path.name.replace(old, new))

    with pytest.raises(TimeNetConnectorError, match=message):
        convert(tmp_path)


@pytest.mark.parametrize(
    ("labels", "acceleration", "message"),
    [
        ("1 1 13 1 300", None, r"labels.txt:1: unknown activity 13"),
        ("1 2 5 1 300", None, r"labels.txt:1: user 2 does not match"),
        ("1 1 5 1 300\n1 1 4 300 600", None, r"labels.txt:2: samples 300 to 600 overlap"),
        ("1 1 5 0 300", None, r"labels.txt:1: samples 0 to 300 .* lie outside"),
        ("1 1 5 1 1001", None, r"labels.txt:1: samples 1 to 1001 .* lie outside"),
        ("2 1 5 1 300", None, r"labels.txt:1: experiment 2 has no sensor files"),
        ("", None, r"experiments \[1\] have no labels"),
        ("1 1 5 1 300", [ACCELERATION] * 999, "999 accelerometer rows but 1000 gyroscope rows"),
        ("1 1 5 1 300", [ACCELERATION, "0.1 nan 0.3", *[ACCELERATION] * 998], r"acc_exp01_user01.txt:2: y is not"),
        ("1 1 5 1 300", [ACCELERATION, "0.1 0.3", *[ACCELERATION] * 998], r"acc_exp01_user01.txt: .*Row #2"),
    ],
    ids=[
        "unknown-activity",
        "label-of-another-person",
        "overlap",
        "before-the-first-sample",
        "after-the-last-sample",
        "label-without-recording",
        "recording-without-label",
        "sensors-of-different-length",
        "missing-reading",
        "missing-column",
    ],
)
def test_source_that_breaks_an_assumption_is_rejected(tmp_path, labels, acceleration, message):
    write_experiment(tmp_path, "exp01_user01", [], acceleration=acceleration)
    (tmp_path / "labels.txt").write_text(labels)
    with pytest.raises(TimeNetConnectorError, match=message):
        convert(tmp_path)
