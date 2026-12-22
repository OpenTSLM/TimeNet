import asyncio
from dataclasses import replace
from datetime import date, datetime, time
from pathlib import Path
import shutil

import edfio
import numpy as np
import pytest
import wfdb

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import LocalizationMode, TemporalLocalizationTask, TimeInterval, read_value
from timenet_connectors.datasets.physionet.chbmit import connector as connector_module
from timenet_connectors.datasets.physionet.chbmit.connector import ChbMitCase, ChbMitConnector, ChbMitSource
from timenet_connectors.datasets.physionet.chbmit.seizures import read_seizure_intervals


# A synthetic release of four cases. These tests write it, and it holds no byte of the real
# release. Every time and seizure in it is invented. The connector maps chb21 to the subject of
# chb01, chb02 to its own and chb24 to none, and that mapping is under test.
_RATE_HZ = 256
_FILE_SECONDS = 11

# The labels of both chb01 files. Position 1 is a placeholder; positions 2 and 4 are both T8-P8.
_CHB01_LABELS = ("FP1-F7", "-", "T8-P8", "FZ-CZ", "T8-P8")

# Each file: its case, its name, its EDF channel labels, and the clock its header states.
_FILES = (
    ("chb01", "chb01_01.edf", _CHB01_LABELS, date(1990, 1, 1), time(23, 59, 50)),
    ("chb01", "chb01_02.edf", _CHB01_LABELS, date(1990, 1, 2), time(0, 0, 4)),
    ("chb02", "chb02_01.edf", ("FP1-F7",), date(1992, 3, 1), time(8, 0, 0)),
    # Name order can differ from time order, as with chb03_24 and chb03_25 in the release.
    ("chb21", "chb21_01.edf", ("FP1-F7", "T8-P8", "T8-P8"), date(1991, 7, 1), time(12, 0, 0)),
    ("chb21", "chb21_02.edf", ("FP1-F7", ".", "T8-P8", "ECG"), date(1991, 7, 1), time(10, 0, 0)),
    ("chb24", "chb24_01.edf", ("FP1-F7",), date(2074, 1, 25), time(16, 0, 0)),
)


# The connector does not check the digests; the download does.
_DIGEST = "0" * 64

# The seizures of each file that has any, in seconds from the file start. The other files have no
# .seizures file, as in the release.
_SEIZURES_S = {"chb01_02.edf": ((3, 6),), "chb21_02.edf": ((2, 4), (8, 10)), "chb24_01.edf": ((1, 5),)}


def _write_seizures(edf_path: Path, samples: list[int], symbols: list[str], rate_hz: int | None = _RATE_HZ) -> Path:
    # wfdb refuses a record name with a dot, so it writes "<name>.seizures", which then gets its release name.
    written_path = edf_path.with_suffix(".seizures")
    wfdb.write_annotations(
        written_path,
        wfdb.Annotation(
            record_name=edf_path.stem, extension="seizures", sample=np.array(samples), symbol=symbols, fs=rate_hz
        ),
    )
    return written_path.replace(edf_path.with_name(f"{edf_path.name}.seizures"))


def _write_edf(path: Path, labels: tuple[str, ...], start: datetime, *, unit: str = "uV") -> None:
    rng = np.random.default_rng(0)
    signals = [
        edfio.EdfSignal(
            rng.uniform(-100, 100, _RATE_HZ * _FILE_SECONDS),
            _RATE_HZ,
            label=label,
            physical_dimension=unit,
            physical_range=(-800.0, 800.0),
            digital_range=(-2048, 2047),
        )
        for label in labels
    ]
    edf = edfio.Edf(signals, starttime=start.time(), data_record_duration=1)
    edf.startdate = start.date()
    edf.write(path)


@pytest.fixture(scope="module")
def source(tmp_path_factory) -> ChbMitSource:
    root = tmp_path_factory.mktemp("chbmit_release")
    cases = []
    for case_id in ("chb01", "chb02", "chb21", "chb24"):
        case_dir = root / case_id
        case_dir.mkdir()
        edf_paths = []
        for file_case, name, labels, start_date, start_time in _FILES:
            if file_case == case_id:
                _write_edf(case_dir / name, labels, datetime.combine(start_date, start_time))
                edf_paths.append(case_dir / name)
                if name in _SEIZURES_S:
                    samples = [second * _RATE_HZ for seizure in _SEIZURES_S[name] for second in seizure]
                    _write_seizures(case_dir / name, samples, ["[", "]"] * len(_SEIZURES_S[name]))
        cases.append(ChbMitCase(case_id=case_id, edf_paths=tuple(edf_paths)))
    subject_info_path = root / "SUBJECT-INFO"
    # The shape of the real file: tabs, a blank line after the header, and a space before one digit.
    subject_info_path.write_text(
        "Case\tGender\tAge (years)\n\nchb01\tF\t 9.5\nchb02\tM\t7\nchb21\tF\t11\n", encoding="utf-8"
    )
    checksums_path = root / "SHA256SUMS.txt"
    # It also lists chb24_21 and its .seizures file, which the connector leaves out.
    listed = [f"{case_id}/{name}" for case_id, name, *_ in _FILES]
    listed += [f"{case_id}/{name}.seizures" for case_id, name, *_ in _FILES if name in _SEIZURES_S]
    listed += ["chb24/chb24_21.edf", "chb24/chb24_21.edf.seizures"]
    checksums_path.write_text("".join(f"{_DIGEST}  {path}\n" for path in listed), encoding="utf-8")
    return ChbMitSource(cases=tuple(cases), subject_info_path=subject_info_path, checksums_path=checksums_path)


@pytest.fixture(scope="module")
def dataset(source) -> TimeFDataset:
    return ChbMitConnector().convert(source)


def _record(dataset: TimeFDataset, file_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["file_name"] == file_name)


def _annotation_value(record: Record, key: str) -> object:
    return read_value(next(one for one in record.annotations if one.key == key).value)


def test_convert_gives_one_record_for_each_edf_file(dataset):
    assert [record.metadata for record in dataset.records] == [
        {"case_id": case_id, "file_name": name} for case_id, name, *_ in _FILES
    ]


def test_a_repeated_label_keeps_the_samples_of_its_own_header_position(dataset, source):
    record = _record(dataset, "chb01_01.edf")
    header_signals = edfio.read_edf(source.cases[0].edf_paths[0]).signals
    by_name = {signal.name: signal for signal in record.signals}
    np.testing.assert_allclose(by_name["T8-P8"].to_numpy(), header_signals[2].data, atol=1e-3)
    np.testing.assert_allclose(by_name["T8-P8 (2)"].to_numpy(), header_signals[4].data, atol=1e-3)
    assert dict(by_name["T8-P8 (2)"].metadata) == {
        "edf_label": "T8-P8",
        "edf_signal_index": 4,
    }


def test_chb21_names_the_subject_of_chb01_chb24_none_and_every_other_case_its_own(dataset):
    subject_of_case = {"chb01": [["chb01"]], "chb02": [["chb02"]], "chb21": [["chb01"]], "chb24": []}
    for record in dataset.records:
        subjects = [read_value(one.value) for one in record.annotations if one.key == "subject_ids"]
        assert subjects == subject_of_case[record.metadata["case_id"]]


def test_the_files_of_a_case_share_one_origin_at_the_start_of_its_earliest_file(dataset):
    offsets_s = {"chb01_01.edf": 0, "chb01_02.edf": 14, "chb21_01.edf": 2 * 60 * 60, "chb21_02.edf": 0}
    for file_name, offset_s in offsets_s.items():
        record = _record(dataset, file_name)
        span = TimeInterval.seconds(offset_s, offset_s + _FILE_SECONDS)
        assert record.time_span == span
        assert {signal.span_us for signal in record.signals} == {(span.start_us, span.end_us)}

    chb01_origin, chb01_02_origin, chb21_origin, chb21_02_origin = (
        _record(dataset, file_name).start_time for file_name in offsets_s
    )
    assert chb01_origin is chb01_02_origin
    assert chb21_origin is chb21_02_origin
    assert chb01_origin is not chb21_origin
    # The header dates are surrogates.
    assert chb01_origin.timestamp is None
    assert _annotation_value(_record(dataset, "chb01_02.edf"), "recording_start_local") == "1990-01-02T00:00:04"


def test_localization_targets_match_the_seizures_files(dataset):
    expected = {
        "chb01_01.edf": (),
        # chb01_02 starts 14 s after chb01_01.
        "chb01_02.edf": (TimeInterval.seconds(17, 20),),
        "chb02_01.edf": (),
        "chb21_01.edf": (),
        "chb21_02.edf": (TimeInterval.seconds(2, 4), TimeInterval.seconds(8, 10)),
        "chb24_01.edf": (TimeInterval.seconds(1, 5),),
    }
    for file_name, targets in expected.items():
        record = _record(dataset, file_name)
        (task,) = (task for task in dataset.iter_tasks() if task.inputs[0] is record)
        assert isinstance(task, TemporalLocalizationTask)
        assert task.targets == targets
        assert task.mode is LocalizationMode.EXHAUSTIVE
        assert tuple(one.span for one in record.annotations if one.key == "seizure") == targets


def test_each_record_states_the_sex_and_age_of_the_child_of_its_case(dataset):
    # chb21 is chb01 at another age, so the age comes from the case, not from the subject.
    for file_name, sex, age in (
        ("chb01_02.edf", "female", 9.5),
        ("chb02_01.edf", "male", 7.0),
        ("chb21_01.edf", "female", 11.0),
    ):
        record = _record(dataset, file_name)
        assert _annotation_value(record, "sex") == sex
        assert _annotation_value(record, "age") == age

    # SUBJECT-INFO has no row for chb24.
    assert not {"sex", "age"} & {one.key for one in _record(dataset, "chb24_01.edf").annotations}


def _convert_one_case(source: ChbMitSource, case: ChbMitCase) -> TimeFDataset:
    return ChbMitConnector().convert(
        ChbMitSource(cases=(case,), subject_info_path=source.subject_info_path, checksums_path=source.checksums_path)
    )


def test_a_case_that_misses_a_listed_file_is_refused(source):
    # Without its first file, chb01 would start at chb01_02 and place it at 0 s.
    chb01 = source.cases[0]
    partial = ChbMitCase(case_id="chb01", edf_paths=chb01.edf_paths[1:])
    with pytest.raises(TimeNetConnectorError, match=r"SHA256SUMS\.txt lists \['chb01_01\.edf', 'chb01_02\.edf'\]"):
        _convert_one_case(source, partial)


def test_a_source_that_holds_a_file_or_a_case_twice_is_refused(source):
    chb02 = source.cases[1]
    twice = ChbMitCase(case_id="chb02", edf_paths=chb02.edf_paths * 2)
    with pytest.raises(TimeNetConnectorError, match=r"holds the EDF files \['chb02_01\.edf', 'chb02_01\.edf'\]"):
        _convert_one_case(source, twice)
    with pytest.raises(TimeNetConnectorError, match="holds a case more than once"):
        ChbMitConnector().convert(
            ChbMitSource(
                cases=(chb02, chb02), subject_info_path=source.subject_info_path, checksums_path=source.checksums_path
            )
        )


_SUBJECT_INFO_HEADER = "Case\tGender\tAge (years)\n"


@pytest.mark.parametrize(
    ("subject_info", "message"),
    [
        ("Case\tSex\tAge\nchb02\tM\t7\n", "does not start with the columns"),
        (_SUBJECT_INFO_HEADER + "chb02\tM\t7\nchb02\tM\t7\n", "a row that is not a new case"),
        (_SUBJECT_INFO_HEADER + "chb02\tM\tnan\n", "states the age 'nan'"),
        (_SUBJECT_INFO_HEADER + "chb02\tM\t-7\n", "states the age '-7'"),
        (_SUBJECT_INFO_HEADER + "chb02\tM\t7\nchb24\tM\t7\n", "states a subject for chb24"),
        (_SUBJECT_INFO_HEADER + "chb01\tF\t9\n", "states no sex and age for chb02"),
    ],
)
def test_invalid_subject_info_is_refused(source, tmp_path, subject_info, message):
    path = tmp_path / "SUBJECT-INFO"
    path.write_text(subject_info, encoding="utf-8")
    with pytest.raises(TimeNetConnectorError, match=message):
        ChbMitConnector().convert(replace(source, cases=(source.cases[1],), subject_info_path=path))


def test_a_missing_or_unlisted_seizures_file_is_refused(source, tmp_path):
    # chb01_02.edf has a listed .seizures file. Without it, its seizure would read as none.
    chb01_paths = tuple(Path(shutil.copy(path, tmp_path / path.name)) for path in source.cases[0].edf_paths)
    with pytest.raises(
        TimeNetConnectorError, match=r"chb01_02\.edf\.seizures: SHA256SUMS\.txt lists it, and it is missing"
    ):
        _convert_one_case(source, ChbMitCase(case_id="chb01", edf_paths=chb01_paths))

    # chb02_01.edf has no listed .seizures file, so one beside it is not from the release.
    chb02_path = _copy_chb02_with_seizures(source, tmp_path, [3 * _RATE_HZ, 6 * _RATE_HZ])
    with pytest.raises(TimeNetConnectorError, match=r"SHA256SUMS\.txt does not list it, and it is there"):
        _convert_one_case(source, ChbMitCase(case_id="chb02", edf_paths=(chb02_path,)))


def _copy_chb02_with_seizures(source: ChbMitSource, directory: Path, samples: list[int]) -> Path:
    (original,) = source.cases[1].edf_paths
    edf_path = Path(shutil.copy(original, directory / original.name))
    _write_seizures(edf_path, samples, ["[", "]"])
    return edf_path


@pytest.mark.parametrize(
    ("labels", "edf_options", "message"),
    [
        (("FP1-XX",), {}, "the channel label 'FP1-XX' names no channel"),
        (("FP1-F7",), {"unit": "mV"}, "channel 'FP1-F7' states the unit 'mV', not 'uV'"),
    ],
)
def test_an_edf_file_the_release_could_not_hold_is_refused(source, tmp_path, labels, edf_options, message):
    edf_path = tmp_path / "chb02_01.edf"
    _write_edf(edf_path, labels, datetime(1992, 3, 1, 8), **edf_options)
    with pytest.raises(TimeNetConnectorError, match=message):
        _convert_one_case(source, ChbMitCase(case_id="chb02", edf_paths=(edf_path,)))


@pytest.mark.parametrize(
    ("samples", "symbols", "message"),
    [
        ([3 * _RATE_HZ, 6 * _RATE_HZ], ["[", "["], r"marks are \['\[', '\['\]"),
        ([3 * _RATE_HZ], ["["], r"marks are \['\['\]"),
        # wfdb writes no sample before the one before it, so a seizure of no length stands for a wrong order.
        ([3 * _RATE_HZ, 3 * _RATE_HZ], ["[", "]"], "does not end after its onset"),
    ],
)
def test_invalid_seizure_marks_are_refused(tmp_path, samples, symbols, message):
    path = _write_seizures(tmp_path / "chb02_01.edf", samples, symbols)
    with pytest.raises(TimeNetConnectorError, match=message):
        read_seizure_intervals(path)


def test_a_seizure_after_the_end_of_its_edf_is_refused(source, tmp_path):
    edf_path = _copy_chb02_with_seizures(source, tmp_path, [3 * _RATE_HZ, 12 * _RATE_HZ])
    checksums_path = tmp_path / "SHA256SUMS.txt"
    listed = source.checksums_path.read_text(encoding="utf-8") + f"{_DIGEST}  chb02/chb02_01.edf.seizures\n"
    checksums_path.write_text(listed, encoding="utf-8")
    with pytest.raises(TimeNetConnectorError, match=r"after the EDF file ends at 11\.0 s"):
        ChbMitConnector().convert(
            replace(source, cases=(ChbMitCase(case_id="chb02", edf_paths=(edf_path,)),), checksums_path=checksums_path)
        )


def test_a_seizures_file_counts_its_marks_at_the_rate_it_states(tmp_path):
    # Whole seconds at 256 Hz too, so at the EDF rate the seizure would land at 2 s to 4 s, not 4 s to 8 s.
    path = _write_seizures(tmp_path / "chb02_01.edf", [4 * 128, 8 * 128], ["[", "]"], rate_hz=128)
    assert read_seizure_intervals(path) == (TimeInterval.seconds(4, 8),)


def test_a_seizures_file_that_states_no_rate_is_refused(tmp_path):
    path = _write_seizures(tmp_path / "chb02_01.edf", [4 * _RATE_HZ, 8 * _RATE_HZ], ["[", "]"], rate_hz=None)
    with pytest.raises(TimeNetConnectorError, match="states no sampling rate above 0: None"):
        read_seizure_intervals(path)


def _checksum_lines(cases: tuple[str, ...]) -> list[str]:
    # chb24_21 and its .seizures file are left out.
    lines = ["i0 SUBJECT-INFO", "d0 chb24/chb24_21.edf", "d1 chb24/chb24_21.edf.seizures"]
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


def test_download_fetches_each_edf_and_seizures_file_with_its_listed_digest(tmp_path, monkeypatch):
    cases = tuple(f"chb{number:02d}" for number in range(1, 25))
    source, (checksums_call, files_call) = _download(tmp_path, monkeypatch, _checksum_lines(cases))
    root = tmp_path / "chbmit-1.0.0"

    assert [(one.url, one.sha256) for one in checksums_call] == [
        (
            "s3://physionet-open/chbmit/1.0.0/SHA256SUMS.txt",
            "f1698efeb9fef887e55cedf6eda13386d9a888db663aec48b2aa194b7b753d2b",
        )
    ]
    expected = [("SUBJECT-INFO", "i0")] + [
        (f"{case_id}/{name}", f"{prefix}-{case_id}")
        for case_id in cases
        for name, prefix in (
            (f"{case_id}_01.edf", "a"),
            (f"{case_id}_02.edf", "b"),
            (f"{case_id}_01.edf.seizures", "x"),
        )
    ]
    assert [(one.url, one.dest, one.sha256) for one in files_call] == [
        (f"s3://physionet-open/chbmit/1.0.0/{path}", root / path, digest) for path, digest in expected
    ]
    assert source.cases[0].edf_paths == (root / "chb01/chb01_01.edf", root / "chb01/chb01_02.edf")
    assert [case.case_id for case in source.cases] == list(cases)
    assert source.subject_info_path == root / "SUBJECT-INFO"
    assert source.checksums_path == root / "SHA256SUMS.txt"
