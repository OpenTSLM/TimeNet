from datetime import datetime, timedelta
import gzip
from pathlib import Path

import numpy as np
import pytest

from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import assert_datasets_equal
from timenet.types import ureg
from timenet_connectors.datasets.icsdataset.hai.connector import (
    FLAGS_SOURCE,
    POINTS_SOURCE,
    TIME_FORMAT,
    DataFile,
    HaiConnector,
    HaiRelease,
    LabelFile,
)
from timenet_connectors.datasets.icsdataset.hai.files import HaiVersion, SourceFile
from timenet_connectors.datasets.icsdataset.hai.points import spec_of


_N_ROWS = 400
_START = {
    HaiVersion.V20_07: datetime(2019, 10, 29, 11, 0, 0),
    HaiVersion.V21_03: datetime(2020, 7, 13, 0, 0, 0),
    HaiVersion.V22_04: datetime(2021, 7, 10, 0, 0, 1),
    HaiVersion.V23_05: datetime(2022, 8, 12, 16, 0, 1),
}
# Give the 22.04 file the same stem as the 23.05 test file to exercise version-aware lookup.
_LABELED = SourceFile(HaiVersion.V23_05, "hai-test1.csv", "0" * 64)
_UNLABELED = SourceFile(HaiVersion.V23_05, "hai-train3.csv", "0" * 64)
_FILES = (
    SourceFile(HaiVersion.V20_07, "test1.csv.gz", "0" * 64),
    SourceFile(HaiVersion.V21_03, "test1.csv.gz", "0" * 64),
    SourceFile(HaiVersion.V22_04, "hai-test1.csv", "0" * 64),
    _LABELED,
    _UNLABELED,
)
_PROCESS_FLAGS = ("attack", "attack_P1", "attack_P2", "attack_P3")
_COLUMNS = {
    HaiVersion.V20_07: ("P1_PIT01", "P3_LT01", "P3_LH", "P3_LCP01D", "P2_On", *_PROCESS_FLAGS),
    HaiVersion.V21_03: ("P3_LIT01", "P2_VYT02", *_PROCESS_FLAGS),
    HaiVersion.V22_04: ("P1_PIT01", "P1_PIT01_HH", "P3_LIT01", "P3_LH01", "P3_LCP01D", "P2_OnOff", "Attack"),
    HaiVersion.V23_05: (
        "P1_PIT01",
        "P1_PIT01_HH",
        "P3_LIT01",
        "x1001_15_ASSIGN_OUT",
        "x1002_07_SETPOINT_OUT",
        "P1_PP04D",
    ),
}
_FORMAT = {
    HaiVersion.V20_07: (";", "time", "\n"),
    HaiVersion.V21_03: (",", "time", "\n"),
    HaiVersion.V22_04: (",", "timestamp", "\r\n"),
    HaiVersion.V23_05: (",", "timestamp", "\r\n"),
}
_ATTACK = range(100, 160)


def _value(version: HaiVersion, column: str, row: int) -> float:
    if column.lower().startswith("attack"):
        return float(row in _ATTACK)
    if column == "P3_LT01":
        return 10.0043 + row / 5
    if column == "P3_LIT01":
        return float(5024 + row)
    if column == "P1_PIT01_HH":
        return 524_320.0 if version == HaiVersion.V23_05 else 4.2
    return round(len(column) * 10 + row * 0.25 + 0.003, 4)


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".gz":
        with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
            stream.write(text)
    else:
        path.write_text(text, encoding="utf-8", newline="")
    return path


def _write_data_file(directory: Path, source: SourceFile, *, skip_row: int | None = None) -> Path:
    delimiter, time_column, line_end = _FORMAT[source.version]
    columns = _COLUMNS[source.version]
    lines = [delimiter.join((time_column, *columns))]
    for row in range(_N_ROWS):
        if row == skip_row:
            continue
        time = _START[source.version] + timedelta(seconds=row)
        cells = [
            str(int(_value(source.version, c, row)))
            if c in source.format.flag_columns
            else repr(_value(source.version, c, row))
            for c in columns
        ]
        lines.append(delimiter.join([time.strftime(TIME_FORMAT), *cells]))
    return _write(directory / source.path, line_end.join(lines) + line_end)


def _write_label_file(directory: Path, *, to_the_minute: bool = True, shift: int = 0) -> Path:
    # label-test2.csv prints its times to the minute, without a leading zero on the hour.
    lines = ["timestamp,label"]
    for row in range(_N_ROWS):
        time = _START[HaiVersion.V23_05] + timedelta(seconds=row + shift)
        stamp = f"{time:%Y-%m-%d} {time.hour}:{time:%M}" if to_the_minute else time.strftime(TIME_FORMAT)
        lines.append(f"{stamp},{int(row in _ATTACK)}")
    return _write(directory / "hai-23.05" / "label-test1.csv", "\r\n".join(lines) + "\r\n")


def _release(directory: Path, *, skip_row: int | None = None, **label_options) -> HaiRelease:
    files = tuple(DataFile(source, _write_data_file(directory, source, skip_row=skip_row)) for source in _FILES)
    label = LabelFile(
        SourceFile(HaiVersion.V23_05, "label-test1.csv", "0" * 64), _write_label_file(directory, **label_options)
    )
    return HaiRelease(files=files, labels={_LABELED.key: label})


def _signals(record) -> dict:
    return {signal.name: signal for signal in record.signals}


def test_every_column_of_every_file_becomes_a_signal(tmp_path):
    dataset = HaiConnector().convert(_release(tmp_path))
    assert [record.metadata["path"] for record in dataset.records] == [source.path for source in _FILES]
    for record, source in zip(dataset.records, _FILES, strict=True):
        assert record.metadata["version"] == source.version.value
        assert record.metadata["file"] == source.stem
        assert record.metadata["start_time_local"] == _START[source.version].strftime(TIME_FORMAT)
        assert record.metadata["n_seconds"] == _N_ROWS
        sources = {one.name: [signal.name for signal in one.signals] for one in record.sources}
        flags = source.format.flag_columns + (("label",) if source == _LABELED else ())
        assert sources[POINTS_SOURCE] == [c for c in _COLUMNS[source.version] if c not in flags]
        assert sources.get(FLAGS_SOURCE, []) == list(flags)
        for name, signal in _signals(record).items():
            column = "attack" if name == "label" else name
            # Exact equality: float64 keeps every digit of the source text.
            np.testing.assert_array_equal(
                signal.to_numpy(), [_value(source.version, column, row) for row in range(_N_ROWS)]
            )


def test_specs_use_canonical_tags_and_version_specific_units(tmp_path):
    old, v21, v22, v23, _ = (_signals(record) for record in HaiConnector().convert(_release(tmp_path)).records)
    assert old["P1_PIT01"].spec.spec_type == "hai_p1_pit01"
    assert old["P1_PIT01"].spec.unit_value == ureg.bar
    assert old["P1_PIT01"].spec.name == "Heat-exchanger outlet pressure"
    assert old["P3_LT01"].spec.spec_type == "hai_p3_lit01"
    assert old["P3_LT01"].spec.unit_value == ureg.percent
    assert old["P3_LT01"].metadata == {"manual_point": "P3_LIT01"}
    for signals in (v21, v22, v23):
        assert signals["P3_LIT01"].spec.spec_type == "hai_p3_lit01_unknown_unit"
        assert signals["P3_LIT01"].spec.unit_value is None
    assert v22["P1_PIT01_HH"].spec.spec_type == "hai_p1_pit01_hh"
    assert v22["P1_PIT01_HH"].spec.unit_value == ureg.bar
    assert v23["P1_PIT01_HH"].spec.spec_type == "hai_p1_pit01_hh_unknown_unit"
    assert v23["P1_PIT01_HH"].spec.unit_value is None
    assert old["P2_On"].spec == v22["P2_OnOff"].spec
    assert v22["P2_OnOff"].spec.unit_value == ureg.dimensionless
    assert v21["P2_VYT02"].spec.spec_type == "hai_p2_vibtr01"
    # The manual prints "-" as the unit of P3_LCP01D, and does not list P3_LH: no unit.
    assert old["P3_LCP01D"].spec.unit_value is None
    assert old["P3_LH"].spec.unit_value is None
    assert old["P3_LH"].metadata == {"manual_point": None}
    # 23.05: the manual ties DCS block 1001.15 to P1_B2016 and gives the other blocks no unit.
    assert v23["x1001_15_ASSIGN_OUT"].spec.spec_type == "hai_p1_b2016"
    assert v23["x1001_15_ASSIGN_OUT"].spec.unit_value == ureg.bar
    assert v23["x1002_07_SETPOINT_OUT"].spec.name == "Output of DCS block 1002.07"
    assert v23["x1002_07_SETPOINT_OUT"].spec.unit_value is None
    assert v23["label"].spec.spec_type == "hai_attack_flag"


@pytest.mark.parametrize("first, second", [("P1_FT01", "P1_FT03"), ("P2_VTR03", "P2_VTR04")])
def test_points_with_the_same_manual_description_have_different_ids(first, second):
    first_spec = spec_of(first, HaiVersion.V22_04)
    second_spec = spec_of(second, HaiVersion.V22_04)
    assert first_spec.name == second_spec.name
    assert first_spec.spec_type == f"hai_{first.lower()}"
    assert second_spec.spec_type == f"hai_{second.lower()}"


def test_a_label_for_a_missing_file_cannot_match_the_same_stem_in_another_version(tmp_path):
    release = _release(tmp_path)
    without_labeled = HaiRelease(
        files=tuple(one for one in release.files if one.source != _LABELED), labels=release.labels
    )
    with pytest.raises(TimeNetConnectorError, match=r"label files name no data file .*hai-23\.05/hai-test1"):
        HaiConnector().convert(without_labeled)


def test_the_dataset_round_trips_through_storage(tmp_path):
    source = tmp_path / "source"
    dataset = HaiConnector().convert(_release(source))
    version_dir = dataset.write(path=tmp_path / "registry")
    with TimeFReader(open_local_version(version_dir)) as reader:
        reader.verify()
        assert_datasets_equal(dataset, reader.read())


def test_each_file_is_parsed_once(tmp_path, monkeypatch):
    calls = []
    read = DataFile.read_columns

    def counted(self, points):
        calls.append(self.source.path)
        return read(self, points)

    monkeypatch.setattr(DataFile, "read_columns", counted)
    dataset = HaiConnector().convert(_release(tmp_path / "source"))
    dataset.write(path=tmp_path / "registry")
    assert sorted(calls) == sorted(source.path for source in _FILES)


def test_a_missing_second_raises(tmp_path):
    with pytest.raises(TimeNetConnectorError, match=r"hai-20\.07/test1\.csv\.gz: data rows 200 and 201 are 2 s apart"):
        HaiConnector().convert(_release(tmp_path, skip_row=200))


def test_a_label_file_that_does_not_line_up_raises(tmp_path):
    with pytest.raises(TimeNetConnectorError, match=r"label-test1\.csv: data row 1 names another time"):
        HaiConnector().convert(_release(tmp_path, to_the_minute=False, shift=1))
