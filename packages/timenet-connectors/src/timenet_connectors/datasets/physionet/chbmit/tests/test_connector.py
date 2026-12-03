import asyncio
from datetime import date, time
from pathlib import Path
import shutil

import edfio
import numpy as np
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.engine import store_dataset
from timenet.errors import TimeFFormatError, TimeNetDownloadError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import (
    US_PER_S,
    ClassificationTask,
    LocalizationMode,
    Split,
    TemporalLocalizationTask,
    TimeInterval,
    read_value,
)
from timenet_connectors.datasets.physionet.chbmit import connector as connector_module
from timenet_connectors.datasets.physionet.chbmit.connector import (
    CASES,
    SHA256SUMS_SHA256,
    SHA256SUMS_URL,
    SUBJECT_SPLITS,
    ChbMitCase,
    ChbMitConnector,
    ChbMitSource,
    parse_checksums,
)


# A synthetic release of two cases. These tests write it, and it holds no byte of the real
# release. The two summaries in fixtures/ have the shape of the real ones; every time and seizure
# in them is invented. The cases are named chb01 and chb21 because the connector maps chb21 to the
# subject of chb01, and that mapping is under test.
_FIXTURES = Path(__file__).parent / "fixtures"
_RATE_HZ = 256
_FILE_SECONDS = 11  # five 2 s windows and one second left over

# The labels of both chb01 files. Position 1 is a placeholder; positions 2 and 4 are both T8-P8.
_CHB01_LABELS = ("FP1-F7", "-", "T8-P8", "FZ-CZ", "T8-P8")

# Each file: its case, its name, its EDF channel labels, and the clock its header states.
_FILES = (
    ("chb01", "chb01_01.edf", _CHB01_LABELS, date(1990, 1, 1), time(23, 59, 50)),
    ("chb01", "chb01_02.edf", _CHB01_LABELS, date(1990, 1, 2), time(0, 0, 4)),
    ("chb21", "chb21_01.edf", ("FP1-F7", "T8-P8", "T8-P8"), date(1991, 7, 1), time(10, 0, 0)),
    ("chb21", "chb21_02.edf", ("FP1-F7", ".", "T8-P8", "ECG"), date(1991, 7, 1), time(12, 0, 0)),
)


def _write_edf(path: Path, labels: tuple[str, ...], start_date: date, start_time: time) -> None:
    rng = np.random.default_rng(0)
    signals = [
        edfio.EdfSignal(
            np.zeros(_RATE_HZ * _FILE_SECONDS)
            if label in {"-", "."}
            else rng.uniform(-100, 100, _RATE_HZ * _FILE_SECONDS),
            _RATE_HZ,
            label=label,
            physical_dimension="uV",
            physical_range=(-800.0, 800.0),
            digital_range=(-2048, 2047),
        )
        for label in labels
    ]
    edf = edfio.Edf(signals, starttime=start_time, data_record_duration=1)
    edf.startdate = start_date
    edf.write(path)


@pytest.fixture(scope="module")
def source(tmp_path_factory) -> ChbMitSource:
    root = tmp_path_factory.mktemp("chbmit_release")
    cases = []
    for case_id in ("chb01", "chb21"):
        case_dir = root / case_id
        case_dir.mkdir()
        summary_path = case_dir / f"{case_id}-summary.txt"
        shutil.copy(_FIXTURES / summary_path.name, summary_path)
        edf_paths = []
        for file_case, name, labels, start_date, start_time in _FILES:
            if file_case == case_id:
                _write_edf(case_dir / name, labels, start_date, start_time)
                edf_paths.append(case_dir / name)
        cases.append(ChbMitCase(case_id=case_id, summary_path=summary_path, edf_paths=tuple(edf_paths)))
    return ChbMitSource(cases=tuple(cases))


@pytest.fixture(scope="module")
def dataset(source) -> TimeFDataset:
    return ChbMitConnector().convert(source)


def _record(dataset: TimeFDataset, file_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["file_name"] == file_name)


def _annotation_value(record: Record, key: str) -> object:
    return read_value(next(one for one in record.annotations if one.key == key).value)


def _tasks_of(dataset: TimeFDataset, record: Record, task_type: type) -> list:
    return [task for task in dataset.iter_tasks() if isinstance(task, task_type) and task.inputs[0] is record]


def test_convert_gives_one_record_for_each_edf_file(dataset):
    assert [record.metadata for record in dataset.records] == [
        {"case_id": case_id, "file_name": name} for case_id, name, *_ in _FILES
    ]
    assert all(record.time_span == TimeInterval.micros(0, _FILE_SECONDS * US_PER_S) for record in dataset.records)


def test_channels_follow_each_file_drop_placeholders_and_number_repeats(dataset):
    chb01_01 = _record(dataset, "chb01_01.edf").sources[0].signals
    assert [signal.name for signal in chb01_01] == ["FP1-F7", "T8-P8", "FZ-CZ", "T8-P8 (2)"]
    chb21_01 = _record(dataset, "chb21_01.edf").sources[0].signals
    assert [signal.name for signal in chb21_01] == ["FP1-F7", "T8-P8", "T8-P8 (2)"]
    # chb21 changes its montage between its two files.
    signals = _record(dataset, "chb21_02.edf").sources[0].signals
    assert [(signal.name, signal.spec.spec_type) for signal in signals] == [
        ("FP1-F7", "eeg"),
        ("T8-P8", "eeg"),
        ("ECG", "ecg"),
    ]


def test_a_signal_keeps_the_samples_of_its_own_header_position(dataset, source):
    # chb21_02 drops the placeholder at position 1, so T8-P8 must still read position 2.
    record = _record(dataset, "chb21_02.edf")
    path = source.cases[1].edf_paths[1]
    expected = edfio.read_edf(path).signals[2].data
    (t8_p8,) = [signal for signal in record.signals if signal.name == "T8-P8"]
    np.testing.assert_allclose(t8_p8.to_numpy(), expected, atol=1e-3)


def test_a_repeated_label_keeps_the_samples_of_its_own_header_position(dataset, source):
    record = _record(dataset, "chb01_01.edf")
    header_signals = edfio.read_edf(source.cases[0].edf_paths[0]).signals
    by_name = {signal.name: signal.to_numpy() for signal in record.signals}
    np.testing.assert_allclose(by_name["T8-P8"], header_signals[2].data, atol=1e-3)
    np.testing.assert_allclose(by_name["T8-P8 (2)"], header_signals[4].data, atol=1e-3)
    assert not np.allclose(header_signals[2].data, header_signals[4].data)


def test_chb21_is_the_subject_of_chb01_and_shares_its_split(dataset):
    for record in dataset.records:
        assert _annotation_value(record, "subject_ids") == ["chb01"]
    assert {task.split for task in dataset.iter_tasks()} == {Split.TRAIN}


def test_case_offset_counts_seconds_from_the_case_start_across_midnight(dataset):
    assert _annotation_value(_record(dataset, "chb01_01.edf"), "case_offset") == 0
    assert _annotation_value(_record(dataset, "chb01_02.edf"), "case_offset") == 14
    assert _annotation_value(_record(dataset, "chb21_02.edf"), "case_offset") == 2 * 60 * 60


def test_a_case_gets_the_split_of_its_subject(source):
    # The fixture files of chb01 under the case id of chb03, a validation subject.
    case = source.cases[0]
    as_chb03 = ChbMitCase(case_id="chb03", summary_path=case.summary_path, edf_paths=case.edf_paths)
    dataset = ChbMitConnector().convert(ChbMitSource(cases=(as_chb03,)))
    assert {task.split for task in dataset.iter_tasks()} == {Split.VALIDATION}


def test_every_case_belongs_to_a_subject_with_a_split():
    subjects = {ChbMitCase(case_id=case_id, summary_path=Path(), edf_paths=()).subject_id for case_id in CASES}
    assert subjects == set(SUBJECT_SPLITS)


def test_case_offset_starts_at_the_earliest_file_when_name_order_is_not_time_order(source, tmp_path):
    # In the release, chb03_25 starts before chb03_24.
    late, early = tmp_path / "chb01_01.edf", tmp_path / "chb01_02.edf"
    _write_edf(late, _CHB01_LABELS, date(1990, 1, 1), time(12, 0, 0))
    _write_edf(early, _CHB01_LABELS, date(1990, 1, 1), time(10, 0, 0))
    case = ChbMitCase(case_id="chb01", summary_path=source.cases[0].summary_path, edf_paths=(late, early))
    dataset = ChbMitConnector().convert(ChbMitSource(cases=(case,)))
    assert _annotation_value(_record(dataset, "chb01_01.edf"), "case_offset") == 2 * 60 * 60
    assert _annotation_value(_record(dataset, "chb01_02.edf"), "case_offset") == 0


def test_localization_targets_match_the_summary(dataset):
    expected = {
        "chb01_01.edf": (),
        "chb01_02.edf": (TimeInterval.seconds(3, 6),),
        "chb21_01.edf": (),
        "chb21_02.edf": (TimeInterval.seconds(2, 4), TimeInterval.seconds(8, 10)),
    }
    for file_name, targets in expected.items():
        record = _record(dataset, file_name)
        (task,) = _tasks_of(dataset, record, TemporalLocalizationTask)
        assert task.mode is LocalizationMode.EXHAUSTIVE
        assert task.targets == targets
        assert tuple(one.span for one in record.annotations if one.key == "seizure") == targets


def test_window_tasks_cover_whole_2_s_windows_and_label_any_overlap(dataset):
    record = _record(dataset, "chb21_02.edf")
    tasks = _tasks_of(dataset, record, ClassificationTask)
    # 11 s give five whole windows; the last second gets no task.
    assert [task.scope for task in tasks] == [TimeInterval.seconds(start, start + 2) for start in range(0, 10, 2)]
    # The seizures are [2, 4) and [8, 10). The window [0, 2) ends where the first one starts, and
    # [4, 6) starts where it ends, so neither overlaps it.
    assert [task.targets for task in tasks] == [
        ("no seizure",),
        ("seizure",),
        ("no seizure",),
        ("no seizure",),
        ("seizure",),
    ]


def test_a_seizure_across_two_windows_labels_both(dataset):
    tasks = _tasks_of(dataset, _record(dataset, "chb01_02.edf"), ClassificationTask)
    assert [task.targets[0] for task in tasks] == ["no seizure", "seizure", "seizure", "no seizure", "no seizure"]


def test_the_dataset_round_trips_through_the_writer(dataset, tmp_path):
    version_dir = store_dataset(dataset, tmp_path / "out")
    with TimeFReader(open_local_version(version_dir)) as reader:
        restored = reader.read()
        tasks = list(restored.iter_tasks())
    assert len(restored.records) == len(_FILES)
    assert len(tasks) == len(_FILES) * (1 + 5)
    record = _record(restored, "chb21_02.edf")
    localization = next(
        task for task in tasks if isinstance(task, TemporalLocalizationTask) and task.inputs[0].id == record.id
    )
    assert localization.targets == (TimeInterval.seconds(2, 4), TimeInterval.seconds(8, 10))


def test_convert_refuses_a_file_whose_header_disagrees_with_the_summary(source, tmp_path):
    case = source.cases[0]
    edf_path = tmp_path / "chb01_01.edf"
    _write_edf(edf_path, ("FP1-F7", "T8-P8"), date(1990, 1, 1), time(23, 59, 50))
    changed = ChbMitCase(case_id="chb01", summary_path=case.summary_path, edf_paths=(edf_path,))
    with pytest.raises(TimeFFormatError, match="the case summary lists"):
        ChbMitConnector().convert(ChbMitSource(cases=(changed,)))


def test_convert_refuses_a_file_the_summary_does_not_list(source, tmp_path):
    case = source.cases[0]
    edf_path = tmp_path / "chb01_03.edf"
    _write_edf(edf_path, _CHB01_LABELS, date(1990, 1, 1), time(23, 59, 50))
    unlisted = ChbMitCase(case_id="chb01", summary_path=case.summary_path, edf_paths=(edf_path,))
    with pytest.raises(TimeFFormatError, match=r"does not list chb01_03\.edf"):
        ChbMitConnector().convert(ChbMitSource(cases=(unlisted,)))


def test_parse_checksums_reads_each_digest_by_release_path(tmp_path):
    path = tmp_path / "SHA256SUMS.txt"
    path.write_text("ab12 chb02/chb02_16+.edf\ncd34 RECORDS\n", encoding="utf-8")
    assert parse_checksums(path) == {"chb02/chb02_16+.edf": "ab12", "RECORDS": "cd34"}


def _checksum_lines(cases: tuple[str, ...]) -> list[str]:
    lines = ["d0 RECORDS", "d1 chb24/chb24-summary.txt", "d2 chb24/chb24_01.edf"]
    for case_id in cases:
        lines += [
            f"s-{case_id} {case_id}/{case_id}-summary.txt",
            f"b-{case_id} {case_id}/{case_id}_02.edf",
            f"a-{case_id} {case_id}/{case_id}_01.edf",
            f"x-{case_id} {case_id}/{case_id}_01.edf.seizures",
        ]
    return lines


def _download(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, lines: list[str]) -> tuple[ChbMitSource, list]:
    calls: list[list] = []

    async def fake_download_files(artifacts):
        calls.append(list(artifacts))
        if len(calls) == 1:
            (checksums,) = artifacts
            checksums.dest.parent.mkdir(parents=True)
            checksums.dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return [artifact.dest for artifact in artifacts]

    monkeypatch.setattr(connector_module, "download_files", fake_download_files)
    return asyncio.run(ChbMitConnector().download_async(tmp_path)), calls


def test_download_fetches_each_summary_and_edf_file_with_its_listed_digest(tmp_path, monkeypatch):
    source, (checksums_call, files_call) = _download(tmp_path, monkeypatch, _checksum_lines(CASES))
    root = tmp_path / "chbmit-1.0.0"

    assert [(one.url, one.sha256) for one in checksums_call] == [(SHA256SUMS_URL, SHA256SUMS_SHA256)]
    expected = [
        (f"{case_id}/{name}", f"{prefix}-{case_id}")
        for case_id in CASES
        for name, prefix in ((f"{case_id}-summary.txt", "s"), (f"{case_id}_01.edf", "a"), (f"{case_id}_02.edf", "b"))
    ]
    assert [(one.url, one.dest, one.sha256) for one in files_call] == [
        (f"s3://physionet-open/chbmit/1.0.0/{path}", root / path, digest) for path, digest in expected
    ]
    assert source.cases[0].edf_paths == (root / "chb01/chb01_01.edf", root / "chb01/chb01_02.edf")
    assert [case.case_id for case in source.cases] == list(CASES)


def test_download_refuses_a_checksum_file_that_lists_no_file_of_a_case(tmp_path, monkeypatch):
    lines = [line for line in _checksum_lines(CASES) if "chb05" not in line]
    with pytest.raises(TimeNetDownloadError, match="chb05"):
        _download(tmp_path, monkeypatch, lines)
