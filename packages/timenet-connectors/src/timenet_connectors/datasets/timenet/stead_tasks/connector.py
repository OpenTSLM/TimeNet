"""The STEAD tasks connector, built on the parent release ``smousavi05/stead``.

It adds all tasks and the split to the recordings of the parent. README.md states each choice.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum, unique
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
    RECORDING_WITHOUT_FADES,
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
from timenet_connectors.splitting import PrecomputedSplitter


SPLITS_PATH = Path(__file__).with_name("splits.json.xz")
"""The split of each clock hour, as generate_splits.py wrote it."""
STEAD_METADATA_SHA256 = "9b9007406ebfef8c182060c8bb4266d29bbc433985f91f7e2dc476c8aca08efe"
"""The digest of the table that the parent is built from. The split was made from this table."""

# The annotation keys of the parent release, and its category of noise. Named here, not imported from the parent
# connector, so that this connector does not load the parent's HDF5 code.
_TRACE_CATEGORY_KEY = "trace_category"
_NOISE_TRACE_CATEGORY = "noise"
_ARRIVAL_KEYS = {Wave.P: "p_arrival", Wave.S: "s_arrival"}
_MAGNITUDE_KEY = "magnitude"
_MAGNITUDE_SCALE_KEY = "magnitude_scale"
_DISTANCE_KEY = "distance"
_DEPTH_KEY = "depth"
_CHANNEL_CODE_KEY = "channel_code"
_IDENTICAL_COMPONENTS_KEY = "identical_components"

# Every accelerometer recording of STEAD is noise.
_ACCELEROMETER_CHANNEL_CODE = "HN"


@unique
class QuestionType(StrEnum):
    """What a task asks. Each task has its type as the ``question_type`` annotation."""

    EARTHQUAKE_DETECTION = "earthquake_detection"
    WINDOWED_ARRIVING_WAVES = "windowed_arriving_waves"
    WINDOWED_ARRIVAL_TIME = "windowed_arrival_time"
    BOTH_ARRIVAL_TIMES = "both_arrival_times"
    MAGNITUDE = "magnitude"
    DISTANCE = "distance"
    DEPTH = "depth"


_QUESTION_TYPE_ANNOTATIONS = {
    question_type: Annotation("question_type", value=question_type.value) for question_type in QuestionType
}

_EARTHQUAKE = "earthquake"
_NOISE = "noise"
_RECORDING_CATEGORIES = LabelSet(
    [
        Label(name=_EARTHQUAKE, description="The recording shows a local earthquake."),
        Label(name=_NOISE, description="The recording shows no known earthquake."),
    ],
    annotations=[Annotation("name", value="recording_category")],
)
_DETECTION_PROMPT = "Does this seismogram show a local earthquake or only noise?"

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
# The answer gives the annotation keys as names, so the prompt states them.
_BOTH_ARRIVAL_TIMES_PROMPT = (
    f"Locate the P arrival ({_ARRIVAL_KEYS[Wave.P]}) and the S arrival ({_ARRIVAL_KEYS[Wave.S]}) of the earthquake."
)
_MAGNITUDE_PROMPT = "What is the magnitude of the earthquake, on the given scale?"
_DISTANCE_PROMPT = "How far is the seismic station from the epicenter of the earthquake, in km?"
_DEPTH_PROMPT = (
    "The given distance is measured along the surface, from the station to the epicenter. "
    "How deep was the earthquake, in km?"
)

_MAX_DISTANCE_PER_DEPTH = 2.0
"""The largest distance, as a multiple of the depth, at which a task asks for the depth. Further away, the depth
hardly changes how long the waves travel."""


@dataclass(frozen=True, slots=True)
class _EarthquakeRecording:
    """An imported record of an earthquake, with the labels that its tasks need."""

    record: Record
    trace_name: str
    hour: datetime
    """The clock hour in which the earthquake began."""
    arrivals: dict[Wave, Annotation]
    arrivals_us: dict[Wave, int]
    magnitude: Annotation
    magnitude_scale: Annotation | None
    distance: Annotation
    depth: Annotation | None
    window_length_us: int
    """The length of all its windows that ask which waves arrive."""


@dataclass(frozen=True, slots=True)
class _NoiseRecording:
    """An imported record of noise."""

    record: Record
    trace_name: str
    hour: datetime
    """The clock hour in which the recording began."""


Recording = _EarthquakeRecording | _NoiseRecording


class SteadTasksConnector(BaseConnector[None]):
    """Connector for ``timenet/stead-tasks``, built from ``smousavi05/stead``."""

    def download(self, cache_dir: Path) -> None:
        """Fetch nothing: every input comes from the parent release."""

    # ruff: ignore[unused-method-argument] (the parent holds every input; nothing is downloaded)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Import the recordings of the parent that the tasks can use, and stream the tasks of each."""
        parent = context.parents[ParentAlias("stead")]
        dataset = TimeFDataset(metadata=self.metadata())
        parent_ids = [record.id for record in parent.iter_records() if not is_noise_by_instrument(record)]
        imported = dataset.import_from(parent, records=parent_ids)
        recordings = [read_recording(imported.records[parent_id]) for parent_id in parent_ids]
        splits = (
            PrecomputedSplitter[Recording]
            .from_file(SPLITS_PATH, source_sha256=STEAD_METADATA_SHA256, key=format_hour)
            .split(recordings)
        )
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


def _find_annotation(record: Record, key: str) -> Annotation | None:
    """Find the annotation of a record with a key, if it has one."""
    found = [annotation for annotation in record.annotations if annotation.key == key]
    if len(found) > 1:
        raise TimeNetConnectorError(f"parent record {record.id} has {len(found)} {key!r} annotations, not one")
    return found[0] if found else None


def _get_annotation(record: Record, key: str) -> Annotation:
    """Get the annotation of a record with a key. Every record that needs it must have it."""
    annotation = _find_annotation(record, key)
    if annotation is None:
        raise TimeNetConnectorError(f"parent record {record.id} has no {key!r} annotation")
    return annotation


def is_noise_by_instrument(record: Record) -> bool:
    """Tell whether the instrument alone shows that a recording is noise: no earthquake recording is like it."""
    channel_code = read_value(_get_annotation(record, _CHANNEL_CODE_KEY).value)
    return (
        channel_code == _ACCELEROMETER_CHANNEL_CODE or _find_annotation(record, _IDENTICAL_COMPONENTS_KEY) is not None
    )


def read_recording(record: Record) -> Recording:
    """Read what the parent states on one record."""
    trace_name = record.metadata.get("trace_name")
    if not isinstance(trace_name, str):
        raise TimeNetConnectorError(f"parent record {record.id} names no trace, got {trace_name!r}")

    if read_value(_get_annotation(record, _TRACE_CATEGORY_KEY).value) == _NOISE_TRACE_CATEGORY:
        start_us = record.start_time.timestamp if record.start_time else None
        if not isinstance(start_us, int):
            raise TimeNetConnectorError(f"{trace_name}: the parent record has no start time")
        start = datetime.fromtimestamp(start_us // US_PER_S, tz=UTC)
        return _NoiseRecording(record=record, trace_name=trace_name, hour=_floor_to_hour(start))

    arrivals = {wave: _get_annotation(record, key) for wave, key in _ARRIVAL_KEYS.items()}
    arrivals_us = {wave: _read_arrival_us(arrival, trace_name) for wave, arrival in arrivals.items()}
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
        arrivals=arrivals,
        arrivals_us=arrivals_us,
        magnitude=_get_annotation(record, _MAGNITUDE_KEY),
        magnitude_scale=_find_annotation(record, _MAGNITUDE_SCALE_KEY),
        distance=_get_annotation(record, _DISTANCE_KEY),
        depth=_find_annotation(record, _DEPTH_KEY),
        window_length_us=pick_length_with_most_answers(arrivals_us[Wave.P], arrivals_us[Wave.S], trace_name, "length"),
    )


def _read_arrival_us(arrival: Annotation, trace_name: str) -> int:
    if not isinstance(arrival.span, TimePoint):
        raise TimeNetConnectorError(f"{trace_name}: {arrival.key!r} is not a point in time, got {arrival.span!r}")
    return arrival.span.start_us


def _read_km(length: Annotation) -> float:
    value = read_value(length.value)
    if not isinstance(value, int | float):
        raise TimeNetConnectorError(f"the parent annotation {length.key!r} is not a number, got {value!r}")
    return value


def format_hour(recording: Recording) -> str:
    """Write the clock hour of a recording as the split file names it, such as ``2018-01-15T05``."""
    return recording.hour.strftime("%Y-%m-%dT%H")


def _floor_to_hour(time: datetime) -> datetime:
    return time.replace(minute=0, second=0, microsecond=0)


def _iter_tasks(recording: Recording, split: Split, earthquake_window_lengths_us: list[int]) -> Iterator[Task]:
    """Give the tasks of one recording.

    The writer calls the stream more than once, so every choice comes from a hash and not from a random generator.

    Yields:
        The tasks in the order of ``QuestionType``. A noise recording has only the first two types.
    """
    yield ClassificationTask(
        inputs=[recording.record],
        prompt=_DETECTION_PROMPT,
        targets=_NOISE if isinstance(recording, _NoiseRecording) else _EARTHQUAKE,
        label_set=_RECORDING_CATEGORIES,
        scope=RECORDING_WITHOUT_FADES,
        split=split,
        annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.EARTHQUAKE_DETECTION]],
    )
    if isinstance(recording, _NoiseRecording):
        yield from _iter_noise_tasks(recording, split, earthquake_window_lengths_us)
        return

    yield from _iter_arriving_waves_tasks(recording, split)
    yield from _iter_arrival_time_tasks(recording, split)
    yield TemporalLocalizationTask(
        inputs=[recording.record],
        prompt=_BOTH_ARRIVAL_TIMES_PROMPT,
        target_annotations=list(recording.arrivals.values()),
        # Some recordings hold a second earthquake that the parent does not mark.
        mode=LocalizationMode.SPARSE,
        split=split,
        annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.BOTH_ARRIVAL_TIMES]],
    )
    yield from _iter_scalar_tasks(recording, split)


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
        # An arrival in the first or the last 2 s of a recording fits in no window.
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
            annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.WINDOWED_ARRIVAL_TIME]],
        )


def _iter_scalar_tasks(recording: _EarthquakeRecording, split: Split) -> Iterator[Task]:
    """Ask for the magnitude, the distance and the depth, each on the whole recording.

    Yields:
        The task on the magnitude if its scale is known, the one on the distance, and the one on the depth if the
        station is near enough.
    """
    if recording.magnitude_scale is not None:
        yield ScalarPredictionTask(
            inputs=[recording.record],
            prompt=_MAGNITUDE_PROMPT,
            input_annotations=[recording.magnitude_scale],
            target_annotations=[recording.magnitude],
            target_name="magnitude",
            split=split,
            annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.MAGNITUDE]],
        )
    yield ScalarPredictionTask(
        inputs=[recording.record],
        prompt=_DISTANCE_PROMPT,
        target_annotations=[recording.distance],
        target_name="distance",
        unit="km",
        split=split,
        annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.DISTANCE]],
    )
    # A depth of 0 mostly means that the catalog states none, and a depth above sea level is negative. Neither passes.
    if recording.depth is not None and _read_km(recording.distance) <= _MAX_DISTANCE_PER_DEPTH * _read_km(
        recording.depth
    ):
        yield ScalarPredictionTask(
            inputs=[recording.record],
            prompt=_DEPTH_PROMPT,
            input_annotations=[recording.distance],
            target_annotations=[recording.depth],
            target_name="depth",
            unit="km",
            split=split,
            annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.DEPTH]],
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
        annotations=[_QUESTION_TYPE_ANNOTATIONS[QuestionType.WINDOWED_ARRIVING_WAVES]],
    )


CONNECTOR = SteadTasksConnector
