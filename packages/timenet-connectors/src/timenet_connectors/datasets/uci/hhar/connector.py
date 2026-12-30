"""The HHAR connector: phones and smartwatches that nine people wore at the same time during six activities.

Each continuous recording of a device becomes one Record with the accelerometer and the gyroscope on their
own time axes. The tasks ask for the activity in windows of six seconds.
"""

from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

import numpy as np

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.types import (
    Annotation,
    ClassificationTask,
    LabelSet,
    Split,
    TimeInterval,
    TimeOrigin,
    TimeSeriesSpec,
    ureg,
)
from timenet.types.text import read_value
from timenet_connectors.datasets.uci.hhar.devices import Delivery, Device, Sensor
from timenet_connectors.datasets.uci.hhar.recordings import MAX_GAP_US, DeviceRecording, find_recordings
from timenet_connectors.datasets.uci.hhar.source_data import ACTIVITY_BY_CODE, AXES, SensorLog, read_sensor_logs
from timenet_connectors.download import ensure_archive


ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/344/heterogeneity+activity+recognition.zip"
ARCHIVE_SHA256 = "8c9f8dd5f50074feaad2c5cec5d927a4fc8366324de26079629a3de3aef0e124"
_ACTIVITY_ARCHIVE = "Activity recognition exp.zip"
"""The archive holds two more archives. The other one, ``Still exp.zip``, has no activities."""

VALIDATION_PARTICIPANTS = frozenset("d")
TEST_PARTICIPANTS = frozenset("ce")
"""The participants of a split are fixed by hand. In every split, at least one participant wore a watch with
usable labels during all six activities. This holds only for participants a to f."""

WINDOW_US = 6_000_000
"""All windows have the same length, because the length of a stretch can show the activity."""

PROMPT = "Which activity is the person doing?"

ACTIVITY = LabelSet(list(ACTIVITY_BY_CODE.values()), annotations=[Annotation("name", value="activity")])

_SPECS = {
    Sensor.ACCELEROMETER: TimeSeriesSpec(
        spec_type="acceleration", name="Acceleration", unit_value=ureg.meter / ureg.second**2, dtype="float64"
    ),
    Sensor.GYROSCOPE: TimeSeriesSpec(
        spec_type="angular_velocity", name="Angular velocity", unit_value=ureg.radian / ureg.second, dtype="float64"
    ),
}
_AXIS_DIRECTIONS = {
    "x": "to the right side of the device",
    "y": "to the top of the device",
    "z": "out of the screen",
}
"""The directions follow from gravity in ``Still exp.zip``, which has recordings of phones and of both watch models
in six known positions."""


def _describe_signal(sensor: Sensor, axis: str) -> str:
    """Describe what a signal measures and along which axis."""
    if sensor is Sensor.ACCELEROMETER:
        return f"Acceleration including gravity along the {axis} axis, which points {_AXIS_DIRECTIONS[axis]}."
    return f"Angular velocity around the {axis} axis, which points {_AXIS_DIRECTIONS[axis]}."


def _get_split(participant: str) -> Split:
    """Return the split of a participant."""
    if participant in VALIDATION_PARTICIPANTS:
        return Split.VALIDATION
    if participant in TEST_PARTICIPANTS:
        return Split.TEST
    return Split.TRAIN


def _create_source(recording: DeviceRecording, start_us: int) -> Source:
    """Create the Source of a recording, with one time axis for each sensor.

    Args:
        recording: The recording.
        start_us: The start of the recording on the timeline of the Record.

    Returns:
        The Source with three Signals for each sensor.
    """
    signals = []
    # The channels have the same order in every Record, no matter which sensor started first.
    for sensor in (sensor for sensor in Sensor if sensor in recording.stretches):
        stretch = recording.stretches[sensor]
        time_offsets_us = start_us + recording.get_offsets_us(sensor)
        for axis, values in zip(AXES, stretch.log.axes, strict=True):
            signal = Signal.from_irregular(
                values[stretch.first : stretch.stop],
                time_offsets_us=time_offsets_us,
                spec=_SPECS[sensor],
                name=f"{sensor}_{axis}",
            )
            signal.annotate(Annotation("description", value=_describe_signal(sensor, axis)))
            signals.append(signal)
    return Source(recording.device.product, signals=signals)


def _create_record(recording: DeviceRecording, session_start_us: int | None, origin: TimeOrigin) -> Record:
    """Create the Record of a recording.

    Args:
        recording: The recording.
        session_start_us: The start of the session of the participant, or ``None`` if the readings arrived
            late. Such a Record gets no activities, because the labels were set when the readings arrived.
        origin: The time origin of the Record.

    Returns:
        The Record, not yet added to a dataset.
    """
    start_us = 0
    activities = []
    if session_start_us is not None:
        start_us = recording.arrival_start_us - session_start_us
        activities = [
            Annotation(
                "activity", value=run.activity, span=TimeInterval.micros(start_us + run.start_us, start_us + run.end_us)
            )
            for run in recording.find_activity_runs()
        ]
    return Record(
        sources=[_create_source(recording, start_us)],
        start_time=origin,
        metadata={
            "device": recording.device.name,
            "delivery": recording.main_stretch.log.delivery.value,
            "first_creation_time_ns": recording.start_ns,
            "index_ranges": {
                sensor.value: [stretch.first, stretch.stop] for sensor, stretch in recording.stretches.items()
            },
        },
        annotations=[
            Annotation("subject_ids", value=[recording.participant]),
            Annotation("device", value=f"{recording.device.product} ({recording.device.name})"),
            Annotation("placement", value=recording.device.placement),
            *activities,
        ],
    )


def _has_readings_throughout(time_offsets_us: np.ndarray, start_us: int, end_us: int) -> bool:
    """Tell whether a sensor has readings in a whole window, without a gap longer than :data:`MAX_GAP_US`."""
    first, stop = np.searchsorted(time_offsets_us, [start_us, end_us])
    times_us = np.concatenate([[start_us], time_offsets_us[first:stop], [end_us]])
    return first < stop and np.diff(times_us).max() <= MAX_GAP_US


def _create_tasks(record: Record, device: Device, split: Split) -> Iterator[ClassificationTask]:
    """Create one task for each window that has one activity and readings of every sensor of the device.

    Args:
        record: The Record of a recording.
        device: The device of the recording.
        split: The split of the participant.

    Yields:
        The tasks in time order.
    """
    signals = {signal.name: signal for signal in record.signals}
    if any(f"{sensor}_x" not in signals for sensor in device.sensors):
        return
    axes = [signals[f"{sensor}_x"].time_offsets_us() for sensor in device.sensors]
    input_annotations = [
        *(annotation for annotation in record.annotations if annotation.key == "placement"),
        *(annotation for signal in record.signals for annotation in signal.annotations),
    ]
    for activity in record.annotations:
        if activity.key != "activity" or not isinstance(activity.span, TimeInterval):
            continue
        for start_us in range(activity.span.start_us, activity.span.exclusive_end - WINDOW_US + 1, WINDOW_US):
            end_us = start_us + WINDOW_US
            if all(_has_readings_throughout(time_offsets_us, start_us, end_us) for time_offsets_us in axes):
                yield ClassificationTask(
                    inputs=[record],
                    prompt=PROMPT,
                    scope=TimeInterval.micros(start_us, end_us),
                    input_annotations=input_annotations,
                    targets=[str(read_value(activity.value))],
                    label_set=ACTIVITY,
                    split=split,
                )


class HHARConnector(BaseConnector[Path]):
    """Connector for the activity experiment of the HHAR dataset."""

    async def download_async(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """Download and extract the release once.

        Args:
            cache_dir: The directory that holds the extracted files.

        Returns:
            The archive of the activity experiment inside the release. Its files are read without extraction.
        """
        root = await ensure_archive(ARCHIVE_URL, cache_dir, filename="hhar.zip", sha256=ARCHIVE_SHA256)
        return root / _ACTIVITY_ARCHIVE

    def convert(self, archive: Path) -> TimeFDataset:
        """Create one Record for each continuous recording of a device, and the tasks on its windows.

        Args:
            archive: The archive from :meth:`download_async`.

        Returns:
            The populated dataset.
        """
        logs: dict[str, dict[str, list[SensorLog]]] = defaultdict(lambda: defaultdict(list))
        for log in read_sensor_logs(archive):
            logs[log.participant][log.device.name].append(log)
        dataset = TimeFDataset(metadata=self.metadata())
        for participant, logs_by_device in sorted(logs.items()):
            recordings = [recording for device in logs_by_device.values() for recording in find_recordings(device)]
            in_time = [recording for recording in recordings if recording.main_stretch.log.delivery is Delivery.PROMPT]
            session_start_us = min(recording.arrival_start_us for recording in in_time)
            session = TimeOrigin(session_start_us)
            for recording in recordings:
                if recording.main_stretch.log.delivery is Delivery.PROMPT:
                    record = _create_record(recording, session_start_us, session)
                else:
                    record = _create_record(recording, None, TimeOrigin())
                dataset.add_record(record)
                dataset.add_tasks(list(_create_tasks(record, recording.device, _get_split(participant))))
        return dataset


CONNECTOR = HHARConnector
