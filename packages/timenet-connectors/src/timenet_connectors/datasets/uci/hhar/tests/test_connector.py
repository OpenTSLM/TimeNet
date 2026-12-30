from collections.abc import Callable, Sequence
from dataclasses import dataclass, field, replace
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask, Split, TimeInterval
from timenet.types.text import read_value
from timenet_connectors.datasets.uci.hhar.connector import HHARConnector
from timenet_connectors.datasets.uci.hhar.devices import Sensor
from timenet_connectors.datasets.uci.hhar.source_data import SOURCE_FILES


HEADER = "Index,Arrival_Time,Creation_Time,x,y,z,User,Model,Device,gt"
ARRIVAL_START_MS = 1_424_700_000_000
CREATION_START_NS = 27_000_000_000_000
"""The clock of a device starts anywhere, for example when the device was switched on."""


@dataclass(frozen=True)
class Readings:
    """The readings of one sensor, 10 per second."""

    sensor: Sensor
    labels: Sequence[str]
    participant: str = "a"
    device: str = "nexus4_1"
    seconds: Sequence[float] = ()
    """The true time of each reading. Without it, the readings are 0.1 seconds apart."""
    stopped_seconds: Callable[[float], float] = field(default=lambda second: 0.0)
    """How long the clock of the device has stood still before a time."""

    def rows(self) -> list[str]:
        """Return the rows in the order of the Index column."""
        seconds = self.seconds or [reading / 10 for reading in range(len(self.labels))]
        return [
            f"{index},{ARRIVAL_START_MS + round(second * 1000) + 2},"
            f"{CREATION_START_NS + round((second - self.stopped_seconds(second)) * 1e9)},"
            f"{index}.25,-0.5,9.8,{self.participant},{self.device.rpartition('_')[0]},{self.device},{label}"
            for index, (second, label) in enumerate(zip(seconds, self.labels, strict=True))
        ]


def convert(path: Path, *readings: Readings, edit: Callable[[list[str]], list[str]] = list) -> TimeFDataset:
    """Write the readings into an archive like that of the release, and convert it.

    ``edit`` changes the rows of each file before they are written.
    """
    archive = path / "Activity recognition exp.zip"
    with ZipFile(archive, "w") as contents:
        for file in SOURCE_FILES:
            is_watch_file = "Watch" in file.path
            rows = [
                row
                for log in readings
                if log.sensor is file.sensor and log.device.startswith(("gear", "lgwatch")) == is_watch_file
                for row in log.rows()
            ]
            contents.writestr(file.path, "\n".join([HEADER, *edit(rows), ""]))
    return HHARConnector().convert(archive)


def both_sensors(readings: Readings) -> tuple[Readings, Readings]:
    return readings, replace(readings, sensor=Sensor.GYROSCOPE)


def windows(dataset: TimeFDataset) -> list[tuple[object, ...]]:
    """Return the start, the end and the target of each task, in seconds."""
    found = []
    for task in dataset.tasks:
        assert isinstance(task, ClassificationTask)
        assert isinstance(task.scope, TimeInterval)
        assert task.targets is not None
        found.append((task.scope.start_us / 1e6, task.scope.exclusive_end / 1e6, *map(read_value, task.targets)))
    return found


def seconds_of(record: Record, signal_name: str) -> list[float]:
    signal = next(signal for signal in record.signals if signal.name == signal_name)
    return (signal.time_offsets_us() / 1e6).tolist()


def test_readings_go_back_to_the_order_in_which_the_device_made_them(tmp_path):
    readings = Readings(Sensor.ACCELEROMETER, ["null"] * 4, device="samsungold_1")
    dataset = convert(tmp_path, readings, edit=lambda rows: [rows[i] for i in (1, 0, 3, 2)] if rows else rows)

    (record,) = dataset.records
    values = {signal.name: signal.to_numpy().tolist() for signal in record.signals}
    assert values == {
        "accelerometer_x": [0.25, 1.25, 2.25, 3.25],
        "accelerometer_y": [-0.5] * 4,
        "accelerometer_z": [9.8] * 4,
    }
    assert seconds_of(record, "accelerometer_x") == [0.0, 0.1, 0.2, 0.3]


def test_pause_in_which_the_clock_of_the_device_stood_still_starts_a_new_record(tmp_path):
    seconds = [*np.arange(0, 7, 0.1), *np.arange(12, 19, 0.1)]
    dataset = convert(
        tmp_path,
        *both_sensors(
            Readings(
                Sensor.ACCELEROMETER,
                ["walk"] * len(seconds),
                seconds=seconds,
                stopped_seconds=lambda second: 4.8 if second >= 12 else 0,
            )
        ),
    )

    first, second = dataset.records
    assert first.start_time is second.start_time
    assert seconds_of(second, "accelerometer_x")[0] == pytest.approx(12)
    assert seconds_of(second, "gyroscope_x")[0] == pytest.approx(12)
    assert windows(dataset) == [(0, 6, "walking"), (12, 18, "walking")]


def test_reading_with_its_own_clock_does_not_separate_the_two_sensors(tmp_path):
    # The gyroscope starts first. Then the first reading of the accelerometer has a creation time that is 0.1 seconds
    # too early, so it becomes a Record of its own.
    accelerometer = Readings(
        Sensor.ACCELEROMETER,
        ["walk"] * 130,
        seconds=[0.05 + reading / 10 for reading in range(130)],
        stopped_seconds=lambda second: 0.1 if second < 0.1 else 0,
    )
    dataset = convert(tmp_path, accelerometer, Readings(Sensor.GYROSCOPE, ["walk"] * 130))

    both, single = sorted(dataset.records, key=lambda record: -len(record.signals))
    assert [len(seconds_of(both, f"{sensor}_x")) for sensor in Sensor] == [129, 130]
    assert len(seconds_of(single, "accelerometer_x")) == 1
    assert windows(dataset) == [(0.15, 6.15, "walking"), (6.15, 12.15, "walking")]


def test_channels_keep_their_order_if_the_gyroscope_starts_first(tmp_path):
    seconds = [0.02 + reading / 10 for reading in range(70)]
    dataset = convert(
        tmp_path,
        Readings(Sensor.ACCELEROMETER, ["walk"] * 70, seconds=seconds),
        Readings(Sensor.GYROSCOPE, ["walk"] * 70),
    )

    (record,) = dataset.records
    assert [signal.name for signal in record.signals] == [
        *(f"accelerometer_{axis}" for axis in "xyz"),
        *(f"gyroscope_{axis}" for axis in "xyz"),
    ]
    assert seconds_of(record, "accelerometer_x")[0] == pytest.approx(0.02)


def test_pause_of_one_sensor_keeps_the_record_and_leaves_out_the_windows_without_its_readings(tmp_path):
    seconds = [second for second in np.arange(0, 24, 0.1) if not 7 <= second < 10]
    dataset = convert(
        tmp_path,
        Readings(Sensor.ACCELEROMETER, ["sit"] * 240),
        Readings(Sensor.GYROSCOPE, ["sit"] * len(seconds), seconds=seconds),
    )

    assert len(dataset.records) == 1
    assert windows(dataset) == [(0, 6, "sitting"), (12, 18, "sitting")]


def test_windows_start_at_each_labelled_stretch_and_unlabelled_time_has_none(tmp_path):
    labels = ["null"] * 20 + ["stairsup"] * 130 + ["stairsdown"] * 50 + ["bike"] * 70
    dataset = convert(tmp_path, Readings(Sensor.ACCELEROMETER, labels, device="samsungold_1"))

    activities = {
        read_value(annotation.value): (annotation.span.start_us / 1e6, annotation.span.exclusive_end / 1e6)
        for annotation in dataset.records[0].annotations
        if annotation.key == "activity" and isinstance(annotation.span, TimeInterval)
    }
    assert activities == {
        "walking upstairs": (2, pytest.approx(14.9, abs=1e-5)),
        "walking downstairs": (15, pytest.approx(19.9, abs=1e-5)),
        "biking": (20, pytest.approx(26.9, abs=1e-5)),
    }
    assert windows(dataset) == [(2, 8, "walking upstairs"), (8, 14, "walking upstairs"), (20, 26, "biking")]


def test_watch_that_sent_its_readings_late_has_readings_but_no_activities(tmp_path):
    late = Readings(Sensor.ACCELEROMETER, ["walk"] * 100, device="lgwatch_2")
    dataset = convert(tmp_path, *both_sensors(late), *both_sensors(replace(late, device="lgwatch_1")))

    in_time, delayed = sorted(dataset.records, key=lambda record: str(record.metadata["device"]))
    assert len(delayed.signals) == 6
    assert delayed.start_time.timestamp is None
    assert "activity" not in {annotation.key for annotation in delayed.annotations}
    assert [task.inputs[0] for task in dataset.tasks] == [in_time]


def test_participant_decides_the_split_and_has_an_own_time_origin(tmp_path):
    dataset = convert(
        tmp_path,
        *(Readings(Sensor.ACCELEROMETER, ["stand"] * 70, participant=name, device="samsungold_1") for name in "abcd"),
    )

    assert [task.split for task in dataset.tasks] == [Split.TRAIN, Split.TRAIN, Split.TEST, Split.VALIDATION]
    assert len({id(record.start_time) for record in dataset.records}) == 4


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        (",walk", ",run", "Phones_accelerometer.csv, row 5: unknown gt 'run'"),
        ("nexus4,nexus4_1", "s3,nexus4_1", "row 5: the model is not that of the device"),
        ("3,14247", "2,14247", "does not count the readings from 0"),
        ("9.8,", "nan,", "row 5: z is not a finite number"),
    ],
    ids=["unknown-label", "wrong-model", "repeated-index", "no-number"],
)
def test_source_that_breaks_an_assumption_is_rejected(tmp_path, old, new, message):
    def edit(rows: list[str]) -> list[str]:
        return [row.replace(old, new, 1) if index == 3 else row for index, row in enumerate(rows)]

    with pytest.raises(TimeNetConnectorError, match=message):
        convert(tmp_path, Readings(Sensor.ACCELEROMETER, ["walk"] * 5), edit=edit)
