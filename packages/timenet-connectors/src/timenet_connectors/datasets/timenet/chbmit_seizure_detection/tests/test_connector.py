from collections.abc import Generator
from contextlib import contextmanager
from datetime import date, time
from pathlib import Path

import edfio
import numpy as np
import pytest
import wfdb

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
from timenet_connectors.datasets.physionet.chbmit.connector import ChbMitCase, ChbMitConnector, ChbMitSource
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.connector import (
    SUBJECT_SPLITS,
    ChbMitSeizureDetectionConnector,
)
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.windows import iter_windows


# A synthetic release of three cases, written by these tests: chb21 (the subject of chb01, in
# train), chb03 (in validation) and chb24 (no subject). Every time and seizure is invented.
# chb21_02 starts 60 s after chb21_01, so the parent places it at 60 s on the timeline of its case.
_RATE_HZ = 256
_FILE_SECONDS = 40
_LABELS = ("FP1-F7", "T8-P8")

# The seizures of each file that has any, in seconds from the file start.
_SEIZURES_S = {"chb21_01.edf": ((16, 19), (36, 38)), "chb21_02.edf": ((1, 3),)}

# The files of each case, with the clock that each header states.
_FILE_STARTS = {
    "chb21": (("chb21_01.edf", time(10, 0, 0)), ("chb21_02.edf", time(10, 1, 0))),
    "chb03": (("chb03_01.edf", time(10, 0, 0)),),
    "chb24": (("chb24_01.edf", time(10, 0, 0)),),
}


def _write_seizures(edf_path: Path, seizures_s: tuple[tuple[int, int], ...]) -> None:
    # wfdb refuses a record name with a dot, so it writes "<name>.seizures", which then gets its release name.
    written_path = edf_path.with_suffix(".seizures")
    samples = [second * _RATE_HZ for seizure in seizures_s for second in seizure]
    wfdb.write_annotations(
        written_path,
        wfdb.Annotation(
            record_name=edf_path.stem,
            extension="seizures",
            sample=np.array(samples),
            symbol=["[", "]"] * len(seizures_s),
            fs=_RATE_HZ,
        ),
    )
    written_path.replace(edf_path.with_name(f"{edf_path.name}.seizures"))


def _write_case(root: Path, case_id: str) -> ChbMitCase:
    case_dir = root / case_id
    case_dir.mkdir()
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
        if file_name in _SEIZURES_S:
            _write_seizures(case_dir / file_name, _SEIZURES_S[file_name])
    return ChbMitCase(case_id=case_id, edf_paths=tuple(edf_paths))


def _convert_parent(root: Path, case_ids: tuple[str, ...]) -> TimeFDataset:
    cases = tuple(_write_case(root, case_id) for case_id in case_ids)
    subject_info_path = root / "SUBJECT-INFO"
    # SUBJECT-INFO has no row for chb24, as in the release.
    subject_info_path.write_text("Case\tGender\tAge (years)\n\nchb03\tF\t14\nchb21\tF\t13\n", encoding="utf-8")
    # The parent checks each case against the list of the release, and does not check the digests.
    listed = [f"{case.case_id}/{path.name}" for case in cases for path in case.edf_paths]
    listed += [f"{path}.seizures" for path in listed if path.split("/")[1] in _SEIZURES_S]
    checksums_path = root / "SHA256SUMS.txt"
    checksums_path.write_text("".join(f"{'0' * 64}  {path}\n" for path in listed), encoding="utf-8")
    return ChbMitConnector().convert(
        ChbMitSource(cases=cases, subject_info_path=subject_info_path, checksums_path=checksums_path)
    )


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
    parent = _convert_parent(tmp_path_factory.mktemp("release"), ("chb21", "chb03", "chb24"))
    with _composed(parent, registry_root) as child:
        yield child


def _record(dataset: TimeFDataset, file_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["file_name"] == file_name)


def _tasks_of(dataset: TimeFDataset, record: Record, task_type: type) -> list:
    return [task for task in dataset.iter_tasks() if isinstance(task, task_type) and task.inputs[0] is record]


def test_a_parent_record_that_names_no_subject_is_left_out(child_dataset):
    assert {record.metadata["case_id"] for record in child_dataset.records} == {"chb21", "chb03"}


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
    assert read_value(task.prompt) == "When do seizures occur in this recording?"


# The windows of each 40 s file, in seconds on the timeline of its case, with the seconds a seizure
# covers. The seizures of chb21_01 are [16, 19) and [36, 38): [7, 16) and [19, 29) only touch the
# first. chb21_02 starts at 60 s, so its seizure from 1 s to 3 s lies at [61, 63) on the case timeline.
_EXPECTED_WINDOWS = {
    "chb21_01.edf": [
        (0, 7, 0), (3, 11, 0), (7, 16, 0), (11, 21, 3), (16, 22, 3), (19, 29, 0), (24, 34, 0), (29, 38, 2),
    ],
    "chb21_02.edf": [
        (60, 66, 2), (63, 73, 0), (68, 74, 0), (71, 79, 0), (75, 81, 0), (78, 85, 0), (81, 90, 0), (85, 93, 0),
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


@pytest.mark.parametrize(
    ("spans", "message"),
    [
        # Half a second of seizure. Without the check, its window would be "seizure" with an overlap of 0 s.
        ((TimeInterval.micros(16_500_000, 17 * US_PER_S),), "does not start and end on a whole second"),
        # Without the check, the window from 11 s to 21 s would hold 13 s of seizure.
        ((TimeInterval.seconds(11, 21), TimeInterval.seconds(16, 19)), "overlap"),
    ],
)
def test_parent_seizures_that_the_windows_cannot_count_are_refused(tmp_path, spans, message):
    parent = _convert_parent(tmp_path, ("chb03",))
    (record,) = parent.records
    for span in spans:
        record.annotate(Annotation("seizure", span=span))
    with (
        pytest.raises(TimeNetConnectorError, match=message),
        _composed(parent, tmp_path / "registry"),
    ):
        pass


def test_every_subject_of_the_parent_has_a_split():
    # The parent names a subject for chb01 to chb23, and chb21 is chb01. chb24 names none, and is left out.
    assert set(SUBJECT_SPLITS) == {f"chb{number:02d}" for number in range(1, 24)} - {"chb21"}


def test_a_window_that_ends_with_its_recording_is_kept():
    windows = list(iter_windows("chb01_03.edf", TimeInterval.seconds(0, 40)))
    assert windows[-1] == TimeInterval.seconds(30, 40)
