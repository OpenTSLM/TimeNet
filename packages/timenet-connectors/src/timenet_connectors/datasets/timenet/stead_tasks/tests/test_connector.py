from collections.abc import Generator
from contextlib import contextmanager
import csv
from pathlib import Path

import h5py
import numpy as np
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.registry import LocalRegistry
from timenet.types import (
    US_PER_S,
    ClassificationTask,
    LocalizationMode,
    ScalarPredictionTask,
    Split,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    read_value,
)
from timenet_connectors.datasets.smousavi05.stead.connector import SteadConnector, SteadSource
from timenet_connectors.datasets.smousavi05.stead.source_data import EarthquakeCells, TraceRow
from timenet_connectors.datasets.timenet.stead_tasks.connector import QuestionType, SteadTasksConnector


# A synthetic STEAD release: 20 hours of one day, each with an earthquake at two stations. Every second hour also has a
# noise recording, so that the split has to balance the noise. Two more noise recordings are from instruments that only
# noise has: an accelerometer, and a station with one component that stands for all three. Every value in it is invented.
_N_HOURS = 20
_COLUMNS = [name for name in TraceRow.model_fields if name != "earthquake"] + list(EarthquakeCells.model_fields)

# Each has a P and an S arrival, in samples of 10 ms. The first can give every answer. In the second, S arrives
# too late after P for a window with both waves, and near the end of the recording.
_ARRIVALS = {"NEAR": (700, 1200), "FAR": (2000.25, 5000)}

# In km. All stations are 102.09 km away, which is less than twice the first depth and more than twice the second.
_DEPTHS = {"NEAR": "60.0", "FAR": "51.0"}

# Station and hour, answer, start and end in seconds. If these change, every window of the release changes, so
# the dataset needs a new version.
_WINDOWS_OF_THE_FIRST_TWO_HOURS = [
    ("FAR 00", "", 21.34, 30.34),
    ("FAR 00", "P", 17.27, 26.27),
    ("FAR 00", "S", 42.0, 51.0),
    ("FAR 00", "at 20.0025 s", 13.65, 20.65),
    ("FAR 00", "at 50.0 s", 46.41, 51.41),
    ("FAR 01", "", 34.68, 44.68),
    ("FAR 01", "P", 14.01, 24.01),
    ("FAR 01", "S", 47.94, 57.94),
    ("FAR 01", "at 20.0025 s", 12.54, 20.54),
    ("FAR 01", "at 50.0 s", 48.63, 56.63),
    ("NEAR 00", "", 16.42, 25.42),
    ("NEAR 00", "P", 2.33, 11.33),
    ("NEAR 00", "P+S", 3.85, 12.85),
    ("NEAR 00", "S", 10.36, 19.36),
    ("NEAR 00", "at 12.0 s", 6.74, 14.74),
    ("NEAR 00", "at 7.0 s", 1.64, 8.64),
    ("NEAR 01", "", 14.42, 21.42),
    ("NEAR 01", "P", 3.65, 10.65),
    ("NEAR 01", "P+S", 6.1, 13.1),
    ("NEAR 01", "S", 9.22, 16.22),
    ("NEAR 01", "at 12.0 s", 4.61, 18.61),
    ("NEAR 01", "at 7.0 s", 1.51, 15.51),
    ("QUIET 00", "", 10.37, 18.37),
    ("QUIET 00", "", 24.71, 34.71),
    ("QUIET 00", "", 40.74, 52.74),
]


_WINDOWED_QUESTION_TYPES = (QuestionType.WINDOWED_ARRIVING_WAVES, QuestionType.WINDOWED_ARRIVAL_TIME)


def _noise_row(hour: int, station: str = "QUIET", channel: str = "HH") -> dict[str, str]:
    return {
        "trace_name_original": f"{station}.XX_20150101{hour:02d}_NO",
        "trace_category": "noise",
        "trace_start_time": f"2015-01-01 {hour:02d}:30:00",
        "trace_channel": channel,
        "station_code": station,
        "station_latitude_deg": "10.5",
        "station_longitude_deg": "-20.25",
        "station_elevation_m": "150.0",
        "split": "train",
    }


def _earthquake_row(hour: int, station: str, **cells: str) -> dict[str, str]:
    p_sample, s_sample = _ARRIVALS[station]
    return (
        _noise_row(hour, station)
        | {
            "trace_name_original": f"{station}.XX_20150101{hour:02d}_EV",
            "trace_category": "earthquake_local",
            # The earthquake begins just before the hour ends, and the recordings start in the next hour.
            "trace_start_time": f"2015-01-01 {hour + 1:02d}:00:05",
            "source_origin_time": f"2015-01-01 {hour:02d}:59:58.12",
            "trace_p_arrival_sample": str(p_sample),
            "trace_p_status": "manual",
            "path_p_travel_sec": "17.08",
            "trace_s_arrival_sample": str(s_sample),
            "trace_s_status": "autopicker",
            "source_id": str(hour),
            "source_latitude_deg": "11.0",
            "source_longitude_deg": "-20.0",
            "source_depth_km": _DEPTHS[station],
            "source_magnitude": "3.6",
            "source_magnitude_type": "ml",
            "source_distance_deg": "0.92",
            "source_distance_km": "102.09",
            "path_back_azimuth_deg": "159.3",
            "trace_snr_db": "[56.8 55.4 47.4]",
            "trace_coda_end_sample": "[[4000.]]",
        }
        | cells
    )


def _convert_parent(root: Path, rows: list[dict[str, str]]) -> TimeFDataset:
    source = SteadSource(metadata_path=root / "metadata.csv", waveforms_path=root / "waveforms.hdf5")
    with source.metadata_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, _COLUMNS, restval="")
        writer.writeheader()
        writer.writerows(row | {"trace_name": f"bucket0${index},:3,:6000"} for index, row in enumerate(rows))
    samples = np.random.default_rng(0).normal(size=(len(rows), 3, 6000)).astype(np.float32)
    for index, row in enumerate(rows):
        if row["station_code"] == "COPIED":
            samples[index] = samples[index, 0]
    with h5py.File(source.waveforms_path, "w") as file:
        file["data/bucket0"] = samples
    return SteadConnector().convert(source)


@contextmanager
def _composed(root: Path, rows: list[dict[str, str]]) -> Generator[TimeFDataset]:
    """Store the parent in a registry, then compose the child from it, as the engine does.

    The parent also holds a noise recording that repeats one component. The child refuses a parent without any.
    """
    store_dataset(_convert_parent(root, [*rows, _noise_row(0, "COPIED")]), root / "registry")
    connector = SteadTasksConnector()
    with open_parents(connector.metadata(), LocalRegistry(root / "registry")) as context:
        yield connector.compose(None, context)


@pytest.fixture(scope="module")
def dataset(tmp_path_factory: pytest.TempPathFactory) -> Generator[TimeFDataset]:
    rows = [_noise_row(0, "SHAKER", "HN")]
    for hour in range(_N_HOURS):
        rows += [_earthquake_row(hour, "NEAR"), _earthquake_row(hour, "FAR")]
        if hour % 2 == 0:
            rows.append(_noise_row(hour))
    with _composed(tmp_path_factory.mktemp("stead"), rows) as child:
        yield child


def _station(record: Record) -> object:
    return next(read_value(one.value) for one in record.annotations if one.key == "station_code")


def _question_type(task: Task) -> object:
    (annotation,) = task.annotations
    assert annotation.key == "question_type"
    return read_value(annotation.value)


def _tasks_of_station(dataset: TimeFDataset, station: str, question_type: QuestionType) -> list[Task]:
    return [
        task
        for task in dataset.iter_tasks()
        if _question_type(task) == question_type and _station(task.inputs[0]) == station
    ]


def _window(task: Task) -> TimeInterval:
    assert isinstance(task.scope, TimeInterval)
    return task.scope


def _answer(task: Task) -> tuple[object, ...]:
    return tuple(read_value(target) for target in task.targets or ())


def _describe_answer(task: Task) -> str:
    if isinstance(task, TemporalLocalizationTask):
        return "+".join(
            f"at {target.start_us / US_PER_S} s" for target in task.targets or () if isinstance(target, TimePoint)
        )
    return "+".join(map(str, _answer(task)))


def _waves_in_window(window: TimeInterval, station: str) -> tuple[str, ...]:
    return tuple(
        wave
        for wave, sample in zip("PS", _ARRIVALS[station], strict=True)
        if window.start_us <= sample * 10_000 < window.end_us
    )


def test_noise_that_the_instrument_gives_away_is_left_out(dataset):
    assert {_station(record) for record in dataset.records} == {"NEAR", "FAR", "QUIET"}


@pytest.mark.parametrize(
    ("station", "answers"),
    [("NEAR", {(), ("P",), ("S",), ("P", "S")}), ("FAR", {(), ("P",), ("S",)})],
)
def test_a_recording_gives_one_window_for_each_answer_it_can_give(dataset, station, answers):
    tasks = _tasks_of_station(dataset, station, QuestionType.WINDOWED_ARRIVING_WAVES)
    assert {_answer(task) for task in tasks} == answers
    assert all(isinstance(task, ClassificationTask) and task.label_set.multi_label for task in tasks)
    # Only half of the recordings, picked by a hash, give a window without an arrival.
    assert 0 < [_answer(task) for task in tasks].count(()) < _N_HOURS
    for record in {task.inputs[0].id: task.inputs[0] for task in tasks}.values():
        windows = {_answer(task): _window(task) for task in tasks if task.inputs[0] is record}
        assert windows.keys() | {()} == answers
        assert len(windows) == sum(task.inputs[0] is record for task in tasks)
        assert len({window.end_us - window.start_us for window in windows.values()}) == 1
        for answer, window in windows.items():
            assert _waves_in_window(window, station) == answer


def test_no_window_is_near_an_arrival_or_in_the_fade_of_a_recording(dataset):
    for task in dataset.iter_tasks():
        if _question_type(task) not in _WINDOWED_QUESTION_TYPES:
            continue
        window = _window(task)
        assert 5 * US_PER_S <= window.end_us - window.start_us <= 15 * US_PER_S
        assert window.start_us >= 1.5 * US_PER_S
        assert window.end_us <= 58.5 * US_PER_S
    for task in _tasks_of_station(dataset, "QUIET", QuestionType.WINDOWED_ARRIVING_WAVES):
        assert _window(task).start_us >= 3 * US_PER_S
        assert _window(task).end_us <= 57 * US_PER_S
    for station, samples in _ARRIVALS.items():
        for task in _tasks_of_station(dataset, station, QuestionType.WINDOWED_ARRIVING_WAVES):
            edges = (_window(task).start_us, _window(task).end_us)
            assert min(abs(edge - sample * 10_000) for edge in edges for sample in samples) >= US_PER_S / 2


def test_a_noise_recording_gives_three_windows_without_an_arrival_that_do_not_overlap(dataset):
    tasks = _tasks_of_station(dataset, "QUIET", QuestionType.WINDOWED_ARRIVING_WAVES)
    assert len(tasks) == 3 * _N_HOURS // 2
    assert {_answer(task) for task in tasks} == {()}
    for first, second, third in zip(tasks[::3], tasks[1::3], tasks[2::3], strict=True):
        assert first.inputs == second.inputs == third.inputs
        assert _window(first).end_us <= _window(second).start_us
        assert _window(second).end_us <= _window(third).start_us


def test_each_arrival_is_asked_for_in_a_window_that_holds_it(dataset):
    tasks = _tasks_of_station(dataset, "FAR", QuestionType.WINDOWED_ARRIVAL_TIME)
    assert len(tasks) == 2 * _N_HOURS
    for task, (wave, at_us) in zip(tasks, [("P", 20_002_500), ("S", 50_000_000)] * _N_HOURS, strict=True):
        assert task.prompt is not None
        assert f"the {wave} wave" in task.prompt.read()
        assert task.targets == (TimePoint.micros(at_us),)
        assert isinstance(task, TemporalLocalizationTask)
        # Exhaustive would claim that a recording holds no second earthquake.
        assert task.mode is LocalizationMode.SPARSE
        assert _window(task).start_us < at_us < _window(task).end_us


@pytest.mark.parametrize(
    ("station", "question_types"),
    [
        ("NEAR", list(QuestionType)),
        ("FAR", [question_type for question_type in QuestionType if question_type != QuestionType.DEPTH]),
        ("QUIET", [QuestionType.EARTHQUAKE_DETECTION, QuestionType.WINDOWED_ARRIVING_WAVES]),
    ],
)
def test_a_recording_gives_each_question_that_its_labels_can_answer(dataset, station, question_types):
    for question_type in QuestionType:
        assert bool(_tasks_of_station(dataset, station, question_type)) == (question_type in question_types)


@pytest.mark.parametrize(
    ("station", "answer", "n_recordings"),
    [("NEAR", "earthquake", _N_HOURS), ("FAR", "earthquake", _N_HOURS), ("QUIET", "noise", _N_HOURS // 2)],
)
def test_detection_shows_the_same_part_of_every_recording(dataset, station, answer, n_recordings):
    tasks = _tasks_of_station(dataset, station, QuestionType.EARTHQUAKE_DETECTION)
    assert [_answer(task) for task in tasks] == [(answer,)] * n_recordings
    assert {task.scope for task in tasks} == {TimeInterval.seconds(3, 57)}


def test_both_arrivals_are_asked_for_on_the_whole_recording(dataset):
    tasks = _tasks_of_station(dataset, "FAR", QuestionType.BOTH_ARRIVAL_TIMES)
    assert len(tasks) == _N_HOURS
    for task in tasks:
        assert isinstance(task, TemporalLocalizationTask)
        assert task.mode is LocalizationMode.SPARSE
        assert task.scope is None
        assert [(one.key, one.span) for one in task.target_annotations] == [
            ("p_arrival", TimePoint.micros(20_002_500)),
            ("s_arrival", TimePoint.micros(50_000_000)),
        ]


@pytest.mark.parametrize(
    ("question_type", "given", "answer"),
    [
        (QuestionType.MAGNITUDE, [("magnitude_scale", "ml", None)], ("magnitude", 3.6, None)),
        (QuestionType.DISTANCE, [], ("distance", 102.09, "km")),
        (QuestionType.DEPTH, [("distance", 102.09, "km")], ("depth", 60.0, "km")),
    ],
)
def test_a_number_is_asked_for_on_the_whole_recording(dataset, question_type, given, answer):
    tasks = _tasks_of_station(dataset, "NEAR", question_type)
    assert len(tasks) == _N_HOURS
    for task in tasks:
        assert isinstance(task, ScalarPredictionTask)
        assert task.scope is None
        assert [(one.key, read_value(one.value), one.unit) for one in task.input_annotations] == given
        assert [(one.key, one.value, one.unit) for one in task.target_annotations] == [answer]
        assert (task.target_name, task.unit) == (answer[0], answer[2])


@pytest.mark.parametrize(
    ("cells", "question_type"),
    [
        ({"source_magnitude_type": "none"}, QuestionType.MAGNITUDE),
        ({"source_depth_km": "None"}, QuestionType.DEPTH),
        ({"source_depth_km": "0.0"}, QuestionType.DEPTH),
        ({"source_depth_km": "-1.2"}, QuestionType.DEPTH),
    ],
)
def test_a_label_that_cannot_be_asked_for_gives_no_task(tmp_path, cells, question_type):
    with _composed(tmp_path, [_earthquake_row(hour, "NEAR", **cells) for hour in range(10)]) as child:
        assert _tasks_of_station(child, "NEAR", question_type) == []
        assert len(_tasks_of_station(child, "NEAR", QuestionType.DISTANCE)) == 10


def test_recordings_of_one_hour_share_a_split_and_every_split_has_earthquakes_and_noise(dataset):
    splits_by_hour: dict[str, set[Split | None]] = {}
    stations_by_split: dict[Split | None, set[object]] = {}
    for task in dataset.iter_tasks():
        record = task.inputs[0]
        # The trace name holds the hour in which the earthquake or the noise recording began.
        splits_by_hour.setdefault(str(record.metadata["trace_name"]).split("_")[1], set()).add(task.split)
        stations_by_split.setdefault(task.split, set()).add(_station(record))
    assert {len(splits) for splits in splits_by_hour.values()} == {1}
    # If these hours change, the split of the release changes too, so the dataset needs a new version.
    assert {hour: splits for hour, splits in splits_by_hour.items() if splits != {Split.TRAIN}} == {
        "2015010105": {Split.TEST},
        "2015010114": {Split.VALIDATION},
        "2015010116": {Split.TEST},
        "2015010119": {Split.VALIDATION},
    }
    assert all(stations == {"NEAR", "FAR", "QUIET"} for stations in stations_by_split.values())


def test_every_build_picks_the_same_windows(dataset):
    windows = [
        (
            f"{_station(task.inputs[0])} {hour}",
            _describe_answer(task),
            _window(task).start_us / US_PER_S,
            _window(task).end_us / US_PER_S,
        )
        for task in dataset.iter_tasks()
        for hour in ("00", "01")
        if _question_type(task) in _WINDOWED_QUESTION_TYPES
        and f"_20150101{hour}_" in str(task.inputs[0].metadata["trace_name"])
    ]
    assert sorted(windows) == _WINDOWS_OF_THE_FIRST_TWO_HOURS


def test_an_arrival_too_close_to_the_edge_of_a_recording_has_no_task(tmp_path):
    # P arrives after 1 s. No window starts in the first 1.5 s, so none can hold it.
    with _composed(
        tmp_path, [_earthquake_row(hour, "FAR", trace_p_arrival_sample="100") for hour in range(10)]
    ) as child:
        tasks = _tasks_of_station(child, "FAR", QuestionType.WINDOWED_ARRIVAL_TIME)
    assert [task.targets for task in tasks] == [(TimePoint.micros(50_000_000),)] * 10


def test_a_depth_of_exactly_half_the_distance_is_asked_for(tmp_path):
    with _composed(tmp_path, [_earthquake_row(hour, "NEAR", source_depth_km="51.045") for hour in range(10)]) as child:
        assert len(_tasks_of_station(child, "NEAR", QuestionType.DEPTH)) == 10


def test_a_parent_that_does_not_mark_identical_components_is_refused(tmp_path):
    store_dataset(_convert_parent(tmp_path, [_noise_row(0)]), tmp_path / "registry")
    connector = SteadTasksConnector()
    with (
        open_parents(connector.metadata(), LocalRegistry(tmp_path / "registry")) as context,
        pytest.raises(TimeNetConnectorError, match="build smousavi05/stead again"),
    ):
        connector.compose(None, context)


@pytest.mark.parametrize(
    ("cells", "message"),
    [
        ({"trace_s_arrival_sample": "700"}, "does not arrive after the P wave"),
        ({"source_origin_time": "unknown"}, "origin time"),
    ],
)
def test_parent_labels_that_the_tasks_cannot_use_are_refused(tmp_path, cells, message):
    with (
        pytest.raises(TimeNetConnectorError, match=message),
        _composed(tmp_path, [_earthquake_row(0, "NEAR", **cells)]),
    ):
        pass
