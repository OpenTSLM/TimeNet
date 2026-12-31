import csv
from pathlib import Path

import h5py
import numpy as np
import pytest

from timenet.dataset import Record, RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    ClassificationTask,
    LocalizationMode,
    ScalarPredictionTask,
    Task,
    TemporalLocalizationTask,
    TimePoint,
    read_value,
)
from timenet_connectors.datasets.smousavi05.stead.connector import SteadConnector, SteadSource
from timenet_connectors.datasets.smousavi05.stead.source_data import EarthquakeCells, TraceRow


# A synthetic release of four traces in the shape of the SeisBench files. Every value in it is invented.
_COLUMNS = [name for name in TraceRow.model_fields if name != "earthquake"] + list(EarthquakeCells.model_fields)
_SAMPLES = np.random.default_rng(0).normal(size=(4, 3, 6000)).astype(np.float32)

_NOISE = {
    "trace_name": "bucket0$0,:3,:6000",
    "trace_name_original": "AAA.XX_201501010000_NO",
    "trace_category": "noise",
    "trace_start_time": "2015-01-01 00:00:00",
    "trace_channel": "HN",
    "station_network_code": "XX",
    "station_code": "AAA",
    "station_latitude_deg": "10.5",
    "station_longitude_deg": "-20.25",
    "station_elevation_m": "150.0",
    "split": "train",
}
_EARTHQUAKE = _NOISE | {
    "trace_name": "bucket0$1,:3,:6000",
    "trace_name_original": "AAA.XX_20150102000000_EV",
    "trace_category": "earthquake_local",
    "trace_start_time": "2015-01-02 00:00:00.960000",
    "trace_channel": "HH",
    "trace_p_arrival_sample": "700.0",
    "trace_p_status": "manual",
    "trace_p_weight": "0.5",
    "path_p_travel_sec": "17.08",
    "trace_s_arrival_sample": "1894.25",
    "trace_s_status": "autopicker",
    "trace_s_weight": "0.9",
    "source_id": "8556349",
    "source_origin_time": "2015-01-01 23:59:50.88",
    "source_origin_uncertainty_sec": "0.1",
    "source_error_sec": "0.2",
    "source_gap_deg": "30.0",
    "source_horizontal_uncertainty_km": "0.4",
    "source_depth_uncertainty_km": "0.5",
    "source_magnitude_author": "CI",
    "source_mechanism_strike_dip_rake": "[10. 20. 30.]",
    "source_latitude_deg": "11.0",
    "source_longitude_deg": "-20.0",
    "source_depth_km": "0.45",
    "source_magnitude": "3.6",
    "source_magnitude_type": "ml",
    "source_distance_deg": "0.92",
    "source_distance_km": "102.09",
    "path_back_azimuth_deg": "159.3",
    "trace_snr_db": "[56.79999924 55.40000153 47.40000153]",
    "trace_coda_end_sample": "[[2896.]]",
}
# The two kinds of trace that lack a label: no magnitude scale, and a coda end after the last sample.
_WITHOUT_SCALE = _EARTHQUAKE | {
    "trace_name": "bucket1$0,:3,:6000",
    "trace_name_original": "BBB.XX_20150102000000_EV",
    "station_network_code": "",
    "trace_p_weight": "",
    "source_depth_km": "None",
    "source_magnitude_type": "none",
}
_LATE_CODA = _EARTHQUAKE | {
    "trace_name": "bucket1$1,:3,:6000",
    "trace_name_original": "TRF.AK_20150225093858_EV",
    "trace_coda_end_sample": "[[6000.]]",
}


def _write_source(root: Path, rows: list[dict[str, str]]) -> SteadSource:
    source = SteadSource(metadata_path=root / "metadata.csv", waveforms_path=root / "waveforms.hdf5")
    with source.metadata_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, _COLUMNS, restval="")
        writer.writeheader()
        writer.writerows(rows)
    with h5py.File(source.waveforms_path, "w") as file:
        file["data/bucket0"], file["data/bucket1"] = _SAMPLES[:2], _SAMPLES[2:]
    return source


@pytest.fixture(scope="module")
def dataset(tmp_path_factory) -> TimeFDataset:
    rows = [_NOISE, _EARTHQUAKE, _WITHOUT_SCALE, _LATE_CODA]
    return SteadConnector().convert(_write_source(tmp_path_factory.mktemp("stead"), rows))


def _record(dataset: TimeFDataset, trace_name: str) -> Record:
    return next(record for record in dataset.records if record.metadata["trace_name"] == trace_name)


def _tasks(dataset: TimeFDataset, trace: dict[str, str]) -> list[Task]:
    record = _record(dataset, trace["trace_name_original"])
    return [task for task in dataset.iter_tasks() if task.inputs == (record,)]


def _targets(task: Task) -> list[object]:
    return [read_value(target) for target in task.targets or ()]


def _annotation_values(record: Record) -> dict[str, object]:
    return {one.key: read_value(one.value) for one in record.annotations if one.span is None}


@pytest.mark.parametrize(("position", "trace"), enumerate([_NOISE, _EARTHQUAKE, _WITHOUT_SCALE, _LATE_CODA]))
def test_each_signal_reads_its_component_of_its_trace(dataset, position, trace):
    record = _record(dataset, trace["trace_name_original"])
    # The waveform file stores the components in the order Z, N, E.
    for row, component in enumerate("ZNE"):
        signal = next(signal for signal in record.signals if signal.name == component)
        np.testing.assert_array_equal(signal.to_numpy(), _SAMPLES[position, row])


def test_earthquake_record_states_the_release_values(dataset):
    record = _record(dataset, _EARTHQUAKE["trace_name_original"])
    assert _annotation_values(record) == {
        "station_code": "AAA",
        "channel_code": "HH",
        "network_code": "XX",
        "magnitude": 3.6,
        "magnitude_scale": "ml",
        "distance": 102.09,
        "depth": 0.45,
        "earthquake_id": "8556349",
    }
    assert {one.key: one.unit for one in record.annotations if one.unit} == {"distance": "km", "depth": "km"}
    assert all(signal.time_axis == RegularAxis.from_rate_hz(100) for signal in record.signals)
    assert {str(signal.spec.unit_value) for signal in record.signals} == {"count"}
    # 2015-01-02T00:00:00.96Z in Unix microseconds.
    assert record.start_time.timestamp == 1_420_156_800_960_000
    assert record.metadata == {
        "trace_name": "AAA.XX_20150102000000_EV",
        "seisbench_trace_name": "bucket0$1,:3,:6000",
        "station_latitude_deg": 10.5,
        "station_longitude_deg": -20.25,
        "station_elevation_m": 150.0,
        "path_p_travel_sec": 17.08,
        "source_origin_time": "2015-01-01 23:59:50.88",
        "source_origin_uncertainty_sec": 0.1,
        "source_error_sec": 0.2,
        "source_gap_deg": 30.0,
        "source_horizontal_uncertainty_km": 0.4,
        "source_depth_uncertainty_km": 0.5,
        "source_magnitude_author": "CI",
        "source_mechanism_strike_dip_rake": "[10. 20. 30.]",
        "source_latitude_deg": 11.0,
        "source_longitude_deg": -20.0,
        "trace_snr_db": "[56.79999924 55.40000153 47.40000153]",
    }


def test_earthquake_tasks_ask_for_category_arrivals_and_magnitude(dataset):
    classification, localization, magnitude = _tasks(dataset, _EARTHQUAKE)
    assert isinstance(classification, ClassificationTask)
    assert _targets(classification) == ["earthquake"]

    assert isinstance(localization, TemporalLocalizationTask)
    assert localization.mode is LocalizationMode.SPARSE
    assert read_value(localization.prompt) == (
        "Locate the P arrival (p_arrival) and the S arrival (s_arrival) of the earthquake."
    )
    assert [(one.key, one.span, one.source, one.occurrence_metadata) for one in localization.target_annotations] == [
        ("p_arrival", TimePoint.micros(7_000_000), "manual", {"weight": 0.5}),
        ("s_arrival", TimePoint.micros(18_942_500), "autopicker", {"weight": 0.9}),
    ]

    assert isinstance(magnitude, ScalarPredictionTask)
    assert "magnitude" in str(read_value(magnitude.prompt))
    assert [read_value(one.value) for one in magnitude.input_annotations] == ["ml"]
    assert [one.value for one in magnitude.target_annotations] == [3.6]


def test_noise_trace_has_only_the_classification_task(dataset):
    (classification,) = _tasks(dataset, _NOISE)
    assert isinstance(classification, ClassificationTask)
    assert _targets(classification) == ["noise"]


def test_trace_without_magnitude_scale_has_no_magnitude_task(dataset):
    task_types = [type(task) for task in _tasks(dataset, _WITHOUT_SCALE)]
    assert task_types == [ClassificationTask, TemporalLocalizationTask]


def test_empty_cells_give_no_annotation_and_no_weight(dataset):
    record = _record(dataset, _WITHOUT_SCALE["trace_name_original"])
    assert _annotation_values(record).keys().isdisjoint({"depth", "network_code", "magnitude_scale"})
    assert [one.occurrence_metadata for one in record.annotations if one.key == "p_arrival"] == [{}]


@pytest.mark.parametrize(("trace", "coda_ends"), [(_EARTHQUAKE, [TimePoint.micros(28_960_000)]), (_LATE_CODA, [])])
def test_coda_end_is_an_annotation_unless_it_lies_after_the_last_sample(dataset, trace, coda_ends):
    annotations = _record(dataset, trace["trace_name_original"]).annotations
    assert [one.span for one in annotations if one.key == "coda_end"] == coda_ends


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        ([_NOISE, _NOISE], "two rows name the trace"),
        ([_NOISE | {"trace_category": "earthquake_local"}], "wrong cells for its category"),
        ([_EARTHQUAKE | {"trace_p_status": "guessed"}], "trace_p_status"),
        ([_NOISE | {"trace_start_time": "2015-13-02 00:00:00"}], "trace_start_time"),
    ],
)
def test_broken_row_stops_the_build(tmp_path, rows, message):
    with pytest.raises(TimeNetConnectorError, match=message):
        SteadConnector().convert(_write_source(tmp_path, rows))


def test_nonfinite_sample_stops_the_build(tmp_path):
    source = _write_source(tmp_path, [_NOISE])
    with h5py.File(source.waveforms_path, "r+") as file:
        file["data/bucket0"][0, 1, 5] = np.nan
    (record,) = SteadConnector().convert(source).records
    with pytest.raises(TimeNetConnectorError, match="finite samples"):
        record.signals[0].to_numpy()
