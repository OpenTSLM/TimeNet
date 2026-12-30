"""The STEAD tasks connector, built on the parent release ``smousavi05/stead``.

It adds windows, tasks and a split to the recordings of the parent. README.md states each choice.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    US_PER_S,
    Annotation,
    ClassificationTask,
    Label,
    LabelSet,
    LocalizationMode,
    ScalarPredictionTask,
    Split,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    read_value,
)
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.timenet.stead_tasks.windows import (
    NOISE_WINDOWS_PER_RECORDING,
    WINDOW_LENGTHS_US,
    ArrivingWaves,
    Wave,
    find_noise_starts,
    find_starts_around_arrival,
    find_starts_by_answer,
    pick_index,
    pick_length_with_most_answers,
    pick_window,
)
from timenet_connectors.splitting import StratifiedSplitter


# The annotation keys of the parent release. Named here, not imported from the parent connector, so that this
# connector does not load the parent's HDF5 code.
_ARRIVAL_KEYS = {Wave.P: "p_arrival", Wave.S: "s_arrival"}
_DISTANCE_KEY = "distance"
_CHANNEL_CODE_KEY = "channel_code"

# Every accelerometer recording of STEAD is noise, so the instrument would give the answer away.
_ACCELEROMETER_CHANNEL_CODE = "HN"

_ARRIVING_WAVES = LabelSet(
    [
        Label(name=Wave.P.value, description="The P wave arrives in this window."),
        Label(name=Wave.S.value, description="The S wave arrives in this window."),
    ],
    multi_label=True,
    annotations=[Annotation("name", value="arriving_waves")],
)
_ARRIVING_WAVES_PROMPT = "Which seismic waves of an earthquake arrive in this window?"
# Task times count from the start of the recording, and a window does not change that (TNET-259).
_ARRIVAL_TIME_PROMPTS = {
    wave: f"When does the {wave.value} wave arrive? Count the time from the start of the recording, not of the window."
    for wave in Wave
}
_DISTANCE_PROMPT = "How far is the seismic station from the epicenter of the earthquake, in km?"


@dataclass(frozen=True, slots=True)
class _EarthquakeRecording:
    """An imported record of an earthquake, with the labels that its tasks need."""

    record: Record
    trace_name: str
    hour: datetime
    """The clock hour in which the earthquake began."""
    arrivals_us: dict[Wave, int]
    distance: Annotation
    window_length_us: int
    """The length of all its windows that ask which waves arrive."""


@dataclass(frozen=True, slots=True)
class _NoiseRecording:
    """An imported record of noise."""

    record: Record
    trace_name: str
    hour: datetime
    """The clock hour in which the recording began."""


_Recording = _EarthquakeRecording | _NoiseRecording


class SteadTasksConnector(BaseConnector[None]):
    """Connector for ``timenet/stead-tasks``, built from ``smousavi05/stead``."""

    def download(self, cache_dir: Path) -> None:
        """Fetch nothing: every input comes from the parent release."""

    # ruff: ignore[unused-method-argument] (the parent holds every input; nothing is downloaded)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Import the recordings of the parent, except those of accelerometers, and stream the tasks of each."""
        parent = context.parents[ParentAlias("stead")]
        dataset = TimeFDataset(metadata=self.metadata())
        parent_ids = [
            record.id
            for record in parent.iter_records()
            if read_value(_get_annotation(record, _CHANNEL_CODE_KEY).value) != _ACCELEROMETER_CHANNEL_CODE
        ]
        imported = dataset.import_from(parent, records=parent_ids)
        recordings = [_read_recording(imported.records[parent_id]) for parent_id in parent_ids]
        splits = StratifiedSplitter[_Recording](
            train_folds=8,
            validation_folds=1,
            test_folds=1,
            stratify_by=type,
            group_by=lambda recording: recording.hour,
        ).split(recordings)
        # Noise windows take their lengths from the earthquakes, or a length would hint at noise.
        earthquake_window_lengths_us = [
            recording.window_length_us for recording in recordings if isinstance(recording, _EarthquakeRecording)
        ]
        dataset.set_task_stream(
            [ClassificationTask, TemporalLocalizationTask, ScalarPredictionTask],
            lambda: (
                task
                for split, members in splits.items()
                for recording in members
                for task in _iter_tasks(recording, split, earthquake_window_lengths_us)
            ),
        )
        return dataset


def _get_annotation(record: Record, key: str) -> Annotation:
    """Get the one annotation of a record with a key."""
    found = [annotation for annotation in record.annotations if annotation.key == key]
    if len(found) != 1:
        raise TimeNetConnectorError(f"parent record {record.id} has {len(found)} {key!r} annotations, not one")
    return found[0]


def _read_recording(record: Record) -> _Recording:
    """Read what the parent states on one record. A record without arrivals is noise."""
    trace_name = record.metadata.get("trace_name")
    if not isinstance(trace_name, str):
        raise TimeNetConnectorError(f"parent record {record.id} names no trace, got {trace_name!r}")

    if not any(annotation.key in _ARRIVAL_KEYS.values() for annotation in record.annotations):
        start_us = record.start_time.timestamp if record.start_time else None
        if not isinstance(start_us, int):
            raise TimeNetConnectorError(f"{trace_name}: the parent record has no start time")
        start = datetime.fromtimestamp(start_us // US_PER_S, tz=UTC)
        return _NoiseRecording(record=record, trace_name=trace_name, hour=_floor_to_hour(start))

    arrivals_us = {wave: _read_arrival_us(record, key) for wave, key in _ARRIVAL_KEYS.items()}
    if arrivals_us[Wave.P] >= arrivals_us[Wave.S]:
        raise TimeNetConnectorError(f"{trace_name}: the S wave does not arrive after the P wave, got {arrivals_us!r}")

    try:
        origin_time = datetime.fromisoformat(str(record.metadata.get("source_origin_time")))
    except ValueError as error:
        raise TimeNetConnectorError(f"{trace_name}: the parent record has no valid origin time: {error}") from error

    return _EarthquakeRecording(
        record=record,
        trace_name=trace_name,
        hour=_floor_to_hour(origin_time.replace(tzinfo=UTC)),
        arrivals_us=arrivals_us,
        distance=_get_annotation(record, _DISTANCE_KEY),
        window_length_us=pick_length_with_most_answers(arrivals_us[Wave.P], arrivals_us[Wave.S], trace_name, "length"),
    )


def _read_arrival_us(record: Record, key: str) -> int:
    span = _get_annotation(record, key).span
    if not isinstance(span, TimePoint):
        raise TimeNetConnectorError(f"parent record {record.id}: {key!r} is not a point in time, got {span!r}")
    return span.start_us


def _floor_to_hour(time: datetime) -> datetime:
    return time.replace(minute=0, second=0, microsecond=0)


def _iter_tasks(recording: _Recording, split: Split, earthquake_window_lengths_us: list[int]) -> Iterator[Task]:
    """Give the tasks of one recording.

    The writer calls the stream more than once, so every choice comes from a hash and not from a random generator.

    Yields:
        The tasks on arriving waves, then those on arrival times, then the one on the distance.
    """
    if isinstance(recording, _NoiseRecording):
        yield from _iter_noise_tasks(recording, split, earthquake_window_lengths_us)
        return

    yield from _iter_arriving_waves_tasks(recording, split)
    yield from _iter_arrival_time_tasks(recording, split)
    yield ScalarPredictionTask(
        inputs=[recording.record],
        prompt=_DISTANCE_PROMPT,
        target_annotations=[recording.distance],
        target_name="distance",
        unit="km",
        split=split,
    )


def _iter_noise_tasks(
    recording: _NoiseRecording, split: Split, earthquake_window_lengths_us: list[int]
) -> Iterator[Task]:
    """Ask, for each window of a noise recording, which waves arrive. None does."""
    for position in range(NOISE_WINDOWS_PER_RECORDING):
        key = (recording.trace_name, position)
        length_us = earthquake_window_lengths_us[pick_index(len(earthquake_window_lengths_us), *key, "length")]
        window = pick_window([find_noise_starts(position, length_us)], length_us, *key, "start")
        yield _build_arriving_waves_task(recording.record, window, (), split)


def _iter_arriving_waves_tasks(recording: _EarthquakeRecording, split: Split) -> Iterator[Task]:
    """Ask which waves arrive, in one window for each answer that the recording can give.

    Only half of the recordings give a window without an arrival. The other half of those windows is noise.

    Yields:
        One task for each window.
    """
    p_us, s_us = recording.arrivals_us[Wave.P], recording.arrivals_us[Wave.S]
    for waves, start_ranges in find_starts_by_answer(p_us, s_us, recording.window_length_us).items():
        if not waves and pick_index(2, recording.trace_name, "gives a window without an arrival"):
            continue
        window = pick_window(start_ranges, recording.window_length_us, recording.trace_name, *waves, "start")
        yield _build_arriving_waves_task(recording.record, window, waves, split)


def _iter_arrival_time_tasks(recording: _EarthquakeRecording, split: Split) -> Iterator[Task]:
    """Ask when each wave arrives, in a window that holds its arrival."""
    for wave, arrival_us in recording.arrivals_us.items():
        key = (recording.trace_name, wave.value, "arrival time")
        length_us = WINDOW_LENGTHS_US[pick_index(len(WINDOW_LENGTHS_US), *key, "length")]
        starts = find_starts_around_arrival(arrival_us, length_us)
        # An arrival in the first or the last half second of a recording fits in no window.
        if not starts:
            continue
        yield TemporalLocalizationTask(
            inputs=[recording.record],
            prompt=_ARRIVAL_TIME_PROMPTS[wave],
            # Not the annotation of the parent: its key would become part of the answer.
            targets=[TimePoint.micros(arrival_us)],
            # Some recordings hold a second earthquake that the parent does not mark.
            mode=LocalizationMode.SPARSE,
            scope=pick_window([starts], length_us, *key, "start"),
            split=split,
        )


def _build_arriving_waves_task(
    record: Record, window: TimeInterval, waves: ArrivingWaves, split: Split
) -> ClassificationTask:
    return ClassificationTask(
        inputs=[record],
        prompt=_ARRIVING_WAVES_PROMPT,
        targets=[wave.value for wave in waves],
        label_set=_ARRIVING_WAVES,
        scope=window,
        split=split,
    )


CONNECTOR = SteadTasksConnector
