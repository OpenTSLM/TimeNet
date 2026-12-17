from collections.abc import Generator
from contextlib import contextmanager
from datetime import date, time
from pathlib import Path

import edfio
import numpy as np
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.prompts import TextPart, VerbosePromptRenderer, render
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import US_PER_S, ClassificationTask, Split, TemporalLocalizationTask, TimeInterval, read_value
from timenet_connectors.datasets.physionet.chbmit.connector import CASES, ChbMitCase, ChbMitConnector, ChbMitSource
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.connector import (
    SUBJECT_SPLITS,
    ChbMitSeizureDetectionConnector,
)
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.windows import (
    MAX_WINDOW_S,
    MIN_WINDOW_S,
    iter_windows,
)


# A synthetic release of two cases, written by these tests: chb21 (the subject of chb01, in train)
# and chb03 (in validation). Every time and seizure is invented. chb21_02 starts 60 s after
# chb21_01, so the parent places it at 60 s on the timeline of its case.
_RATE_HZ = 256
_FILE_SECONDS = 40
_LABELS = ("FP1-F7", "T8-P8")

_SUMMARY_HEAD = """Data Sampling Rate: 256 Hz
*************************

Channels in EDF Files:
**********************
Channel 1: FP1-F7
Channel 2: T8-P8
"""

_SUMMARIES = {
    "chb21": _SUMMARY_HEAD
    + """
File Name: chb21_01.edf
File Start Time: 10:00:00
File End Time: 10:00:40
Number of Seizures in File: 2
Seizure 1 Start Time: 16 seconds
Seizure 1 End Time: 19 seconds
Seizure 2 Start Time: 36 seconds
Seizure 2 End Time: 38 seconds

File Name: chb21_02.edf
File Start Time: 10:01:00
File End Time: 10:01:40
Number of Seizures in File: 0
""",
    "chb03": _SUMMARY_HEAD
    + """
File Name: chb03_01.edf
File Start Time: 10:00:00
File End Time: 10:00:40
Number of Seizures in File: 0
""",
}

# The files of each case, with the clock that each header states.
_FILE_STARTS = {
    "chb21": (("chb21_01.edf", time(10, 0, 0)), ("chb21_02.edf", time(10, 1, 0))),
    "chb03": (("chb03_01.edf", time(10, 0, 0)),),
}


def _write_case(root: Path, case_id: str) -> ChbMitCase:
    case_dir = root / case_id
    case_dir.mkdir()
    summary_path = case_dir / f"{case_id}-summary.txt"
    summary_path.write_text(_SUMMARIES[case_id], encoding="utf-8")
    rng = np.random.default_rng(0)
    edf_paths = []
    for file_name, start_time in _FILE_STARTS[case_id]:
        signals = [
            edfio.EdfSignal(
                rng.uniform(-100, 100, _RATE_HZ * _FILE_SECONDS),
                _RATE_HZ,
                label=label,
                physical_dimension="uV",
                physical_range=(-800.0, 800.0),
                digital_range=(-2048, 2047),
            )
            for label in _LABELS
        ]
        edf = edfio.Edf(signals, starttime=start_time, data_record_duration=1)
        edf.startdate = date(1990, 1, 1)
        edf.write(case_dir / file_name)
        edf_paths.append(case_dir / file_name)
    return ChbMitCase(case_id=case_id, summary_path=summary_path, edf_paths=tuple(edf_paths))


@contextmanager
def _composed(tmp_path: Path, parent: TimeFDataset | None = None) -> Generator[TimeFDataset]:
    """Store the parent in a registry, then compose the child from it, as the engine does."""
    if parent is None:
        cases = tuple(_write_case(tmp_path / "release", case_id) for case_id in ("chb21", "chb03"))
        parent = ChbMitConnector().convert(ChbMitSource(cases=cases))
    root = tmp_path / "registry"
    store_dataset(parent, root)
    connector = ChbMitSeizureDetectionConnector()
    with open_parents(connector.metadata(), LocalRegistry(root)) as context:
        yield connector.compose(None, context)


@pytest.fixture
def release_dir(tmp_path: Path) -> Path:
    (tmp_path / "release").mkdir()
    return tmp_path


def _record(dataset: TimeFDataset, file_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["file_name"] == file_name)


def _tasks_of(dataset: TimeFDataset, record: Record, task_type: type) -> list:
    return [task for task in dataset.iter_tasks() if isinstance(task, task_type) and task.inputs[0] is record]


def test_the_tasks_of_each_record_take_the_split_of_its_subject(release_dir):
    with _composed(release_dir) as dataset:
        # chb21 is chb01, a train subject; chb03 is a validation subject.
        for file_name, split in (("chb21_01.edf", Split.TRAIN), ("chb03_01.edf", Split.VALIDATION)):
            tasks = [task for task in dataset.iter_tasks() if task.inputs[0] is _record(dataset, file_name)]
            assert {task.split for task in tasks} == {split}


def test_each_record_gets_its_localization_task_again_with_the_targets_of_the_parent(release_dir):
    with _composed(release_dir) as dataset:
        record = _record(dataset, "chb21_01.edf")
        (task,) = _tasks_of(dataset, record, TemporalLocalizationTask)
        assert task.targets == (TimeInterval.seconds(16, 19), TimeInterval.seconds(36, 38))


# The windows of each 40 s file, in seconds on the timeline of its case, with the seconds a seizure
# covers. The seizures of chb21_01 are [16, 19) and [36, 38): [7, 16) and [19, 29) only touch the
# first. chb21_02 starts at 60 s and has none, and neither has chb03_01.
_EXPECTED_WINDOWS = {
    "chb21_01.edf": [
        (0, 7, 0), (3, 11, 0), (7, 16, 0), (11, 21, 3), (16, 22, 3), (19, 29, 0), (24, 34, 0), (29, 38, 2),
    ],
    "chb21_02.edf": [
        (60, 66, 0), (63, 73, 0), (68, 74, 0), (71, 79, 0), (75, 81, 0), (78, 85, 0), (81, 90, 0), (85, 93, 0),
        (89, 99, 0),
    ],
    "chb03_01.edf": [
        (0, 6, 0), (3, 10, 0), (6, 16, 0), (11, 17, 0), (14, 20, 0), (17, 25, 0), (21, 30, 0), (25, 34, 0),
        (29, 35, 0),
    ],
}  # fmt: skip


def test_each_window_task_states_its_seizure_overlap_and_is_seizure_when_it_is_not_zero(release_dir):
    with _composed(release_dir) as dataset:
        for file_name, expected in _EXPECTED_WINDOWS.items():
            tasks = _tasks_of(dataset, _record(dataset, file_name), ClassificationTask)
            found = []
            for task in tasks:
                (annotation,) = task.annotations
                assert (annotation.key, annotation.unit) == ("seizure_overlap", "second")
                overlap_s = read_value(annotation.value)
                assert task.targets == (("seizure",) if overlap_s else ("no seizure",))
                found.append((task.scope.start_us // US_PER_S, task.scope.end_us // US_PER_S, overlap_s))
            assert found == expected


def test_the_prompt_of_a_window_task_does_not_give_its_seizure_overlap_away(release_dir):
    with _composed(release_dir) as dataset:
        version_dir = store_dataset(dataset, release_dir / "registry")
    with TimeFReader(open_local_version(version_dir)) as reader:
        stored = reader.read()
        task = next(task for task in stored.iter_tasks() if task.targets == ("seizure",))
        assert task.annotations
        prompt = render(task, VerbosePromptRenderer())
    text = "".join(part.text for part in prompt.input if isinstance(part, TextPart))
    assert "seizure_overlap" not in text
    assert "a marked seizure covers" not in text


def test_the_writer_stores_every_task_of_the_stream(release_dir):
    with _composed(release_dir) as dataset:
        # A child is stored in the registry of its parent.
        version_dir = store_dataset(dataset, release_dir / "registry")
        expected = sum(1 for _ in dataset.iter_tasks())
    with TimeFReader(open_local_version(version_dir)) as reader:
        assert sum(1 for _ in reader.read().iter_tasks()) == expected


def test_a_parent_record_whose_subject_has_no_split_is_refused(release_dir):
    case = _write_case(release_dir / "release", "chb03")
    parent = ChbMitConnector().convert(ChbMitSource(cases=(case,)))
    (record,) = parent.records
    record.annotations = [
        one if one.key != "subject_ids" else type(one)("subject_ids", value=["chb24"]) for one in record.annotations
    ]
    with pytest.raises(TimeNetConnectorError, match="subject 'chb24' has no split"), _composed(release_dir, parent):
        pass


def test_a_parent_seizure_that_does_not_start_on_a_whole_second_is_refused(release_dir):
    case = _write_case(release_dir / "release", "chb21")
    parent = ChbMitConnector().convert(ChbMitSource(cases=(case,)))
    record = _record(parent, "chb21_01.edf")
    record.annotations = [
        one if one.key != "seizure" else type(one)("seizure", span=TimeInterval.micros(16_500_000, 19 * US_PER_S))
        for one in record.annotations
    ]
    with (
        pytest.raises(TimeNetConnectorError, match="does not start and end on a whole second"),
        _composed(release_dir, parent),
    ):
        pass


def test_every_case_of_the_parent_belongs_to_a_subject_with_a_split():
    subjects = {ChbMitCase(case_id=case_id, summary_path=Path(), edf_paths=()).subject_id for case_id in CASES}
    assert subjects == set(SUBJECT_SPLITS)


def test_windows_last_6_to_10_s_and_each_starts_half_the_previous_length_later():
    duration_us = 3600 * US_PER_S
    windows = list(iter_windows("chb01_03.edf", TimeInterval.micros(0, duration_us)))
    lengths_s = [(window.end_us - window.start_us) // US_PER_S for window in windows]
    assert set(lengths_s) == set(range(MIN_WINDOW_S, MAX_WINDOW_S + 1))
    assert windows[0].start_us == 0
    for previous, length_s, window in zip(windows, lengths_s, windows[1:], strict=False):
        assert window.start_us == previous.start_us + (length_s // 2) * US_PER_S
    # The stretch after the last window was too short for the next drawn length, so shorter than 10 s.
    assert duration_us - (windows[-1].start_us + (lengths_s[-1] // 2) * US_PER_S) < MAX_WINDOW_S * US_PER_S


def test_the_windows_of_a_file_depend_only_on_its_name():
    def windows_of(name: str) -> list[tuple[int, int]]:
        return [
            (window.start_us // US_PER_S, window.end_us // US_PER_S)
            for window in iter_windows(name, TimeInterval.seconds(0, 40))
        ]

    # Pinned, so a change of the hash or the step that would move the windows of a published release
    # fails here.
    assert windows_of("chb01_03.edf") == [(0, 6), (3, 13), (8, 18), (13, 21), (17, 27), (22, 31), (26, 34), (30, 40)]
    assert windows_of("chb01_04.edf") != windows_of("chb01_03.edf")
