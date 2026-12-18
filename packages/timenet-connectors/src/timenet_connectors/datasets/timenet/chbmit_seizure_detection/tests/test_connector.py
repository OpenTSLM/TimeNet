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
from timenet.types import (
    US_PER_S,
    Annotation,
    ClassificationTask,
    Split,
    TemporalLocalizationTask,
    TimeInterval,
    read_value,
)
from timenet_connectors.datasets.physionet.chbmit.connector import CASES, ChbMitCase, ChbMitConnector, ChbMitSource
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.connector import (
    SUBJECT_SPLITS,
    ChbMitSeizureDetectionConnector,
)
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.windows import iter_windows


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
def _composed(parent: TimeFDataset, registry_root: Path) -> Generator[TimeFDataset]:
    """Store the parent in a registry, then compose the child from it, as the engine does."""
    store_dataset(parent, registry_root)
    connector = ChbMitSeizureDetectionConnector()
    with open_parents(connector.metadata(), LocalRegistry(registry_root)) as context:
        yield connector.compose(None, context)


@pytest.fixture(scope="module")
def registry_root(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return tmp_path_factory.mktemp("registry")


@pytest.fixture(scope="module")
def child_dataset(tmp_path_factory: pytest.TempPathFactory, registry_root: Path) -> Generator[TimeFDataset]:
    """The child of the synthetic release, composed once for the tests that only read it."""
    release_root = tmp_path_factory.mktemp("release")
    cases = tuple(_write_case(release_root, case_id) for case_id in ("chb21", "chb03"))
    parent = ChbMitConnector().convert(ChbMitSource(cases=cases))
    with _composed(parent, registry_root) as child:
        yield child


def _record(dataset: TimeFDataset, file_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["file_name"] == file_name)


def _tasks_of(dataset: TimeFDataset, record: Record, task_type: type) -> list:
    return [task for task in dataset.iter_tasks() if isinstance(task, task_type) and task.inputs[0] is record]


def test_the_tasks_of_each_record_take_the_split_of_its_subject(child_dataset):
    # chb21 is chb01, a train subject; chb03 is a validation subject.
    for file_name, split in (("chb21_01.edf", Split.TRAIN), ("chb03_01.edf", Split.VALIDATION)):
        record = _record(child_dataset, file_name)
        tasks = [task for task in child_dataset.iter_tasks() if task.inputs[0] is record]
        assert {task.split for task in tasks} == {split}


def test_each_record_gets_its_localization_task_again_with_the_targets_of_the_parent(child_dataset):
    record = _record(child_dataset, "chb21_01.edf")
    (task,) = _tasks_of(child_dataset, record, TemporalLocalizationTask)
    assert task.targets == (TimeInterval.seconds(16, 19), TimeInterval.seconds(36, 38))


# The windows of each 40 s file, in seconds on the timeline of its case, with the seconds a seizure
# covers. The seizures of chb21_01 are [16, 19) and [36, 38): [7, 16) and [19, 29) only touch the
# first. chb21_02 starts at 60 s and has none.
_EXPECTED_WINDOWS = {
    "chb21_01.edf": [
        (0, 7, 0), (3, 11, 0), (7, 16, 0), (11, 21, 3), (16, 22, 3), (19, 29, 0), (24, 34, 0), (29, 38, 2),
    ],
    "chb21_02.edf": [
        (60, 66, 0), (63, 73, 0), (68, 74, 0), (71, 79, 0), (75, 81, 0), (78, 85, 0), (81, 90, 0), (85, 93, 0),
        (89, 99, 0),
    ],
}  # fmt: skip


def test_each_window_task_states_its_seizure_overlap_and_is_seizure_when_it_is_not_zero(child_dataset):
    for file_name, expected in _EXPECTED_WINDOWS.items():
        found = []
        for task in _tasks_of(child_dataset, _record(child_dataset, file_name), ClassificationTask):
            (annotation,) = task.annotations
            assert (annotation.key, annotation.unit) == ("seizure_overlap", "second")
            overlap_s = read_value(annotation.value)
            assert task.targets == (("seizure",) if overlap_s else ("no seizure",))
            found.append((task.scope, overlap_s))
        assert found == [(TimeInterval.seconds(start_s, end_s), overlap_s) for start_s, end_s, overlap_s in expected]


def test_the_prompt_of_a_window_task_does_not_give_its_seizure_overlap_away(child_dataset, registry_root):
    # A child is stored in the registry of its parent.
    version_dir = store_dataset(child_dataset, registry_root)
    with TimeFReader(open_local_version(version_dir)) as reader:
        stored = reader.read()
        task = next(task for task in stored.iter_tasks() if task.targets == ("seizure",))
        (seizure_overlap,) = task.annotations
        prompt = render(task, VerbosePromptRenderer())
    text = "".join(part.text for part in prompt.input if isinstance(part, TextPart))
    assert seizure_overlap.key not in text
    assert seizure_overlap.description and seizure_overlap.description not in text


def test_a_parent_seizure_that_does_not_start_on_a_whole_second_is_refused(tmp_path):
    case = _write_case(tmp_path, "chb03")
    parent = ChbMitConnector().convert(ChbMitSource(cases=(case,)))
    (record,) = parent.records
    # Half a second of seizure. Without the check, its window would be "seizure" with an overlap of 0 s.
    record.annotate(Annotation("seizure", span=TimeInterval.micros(16_500_000, 17 * US_PER_S)))
    with (
        pytest.raises(TimeNetConnectorError, match="does not start and end on a whole second"),
        _composed(parent, tmp_path / "registry"),
    ):
        pass


def test_every_case_of_the_parent_belongs_to_a_subject_with_a_split():
    subjects = {ChbMitCase(case_id=case_id, summary_path=Path(), edf_paths=()).subject_id for case_id in CASES}
    assert subjects == set(SUBJECT_SPLITS)


def test_a_window_that_ends_with_its_recording_is_kept():
    windows = list(iter_windows("chb01_03.edf", TimeInterval.seconds(0, 40)))
    assert windows[-1] == TimeInterval.seconds(30, 40)
