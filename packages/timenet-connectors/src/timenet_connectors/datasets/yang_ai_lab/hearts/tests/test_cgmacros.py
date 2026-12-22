from fractions import Fraction
import pickle

import numpy as np
import pandas as pd
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.types import TimeSeriesSpec, read_value
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.corpus import CgmacrosCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import (
    corpus_composed_from_registry,
    store_original_release,
)


_DIRECTORY = "cgmacros/non_meal_imputation_cgm_only"
_MINUTES = 120
_ONE_READING_PER_MINUTE_HZ = Fraction(1, 60)


def _original_recording() -> Record:
    """One CGMacros participant with a reading per minute, as the original release stores it."""
    axis = RegularAxis.from_rate_hz(_ONE_READING_PER_MINUTE_HZ)
    readings = {"Libre GL": np.arange(_MINUTES, dtype=float) + 100, "HR": np.full(_MINUTES, 70.0)}
    signals = tuple(
        Signal(
            name=column,
            data=values,
            time_axis=axis,
            spec=TimeSeriesSpec(spec_type=column, name=column, dtype="float64", unit_value=None),
        )
        for column, values in readings.items()
    )
    return Record(
        sources=(Source(name="sensors", signals=signals),),
        metadata={"source_record_id": "cgmacros-CGMacros-001", "recording_start_local": "2024-01-25 00:00:00"},
    )


@pytest.fixture
def corpus_registry_and_case(tmp_path):
    corpus = CgmacrosCorpus({_DIRECTORY: TASKS[_DIRECTORY]})
    registry = tmp_path / "registry"
    store_original_release(registry, corpus, [_original_recording()])
    timestamps = pd.date_range("2024-01-25", periods=_MINUTES, freq="min").astype(str)
    window = pd.DataFrame({"Timestamp": timestamps, "Libre GL": np.arange(_MINUTES, dtype=float) + 100})
    window.loc[30:59, "Libre GL"] = 0
    case = {
        "subject_id": "CGMacros-001",
        "window_df": window,
        "mask_indices": pd.Index(range(30, 60)),
        "mask_start": timestamps[30],
        "mask_end": timestamps[59],
        "GT": list(range(130, 160)),
    }
    _write_case(tmp_path / "cases", case)
    return corpus, registry, tmp_path / "cases", case


def _write_case(cases, case):
    folder = cases / _DIRECTORY
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "0.pkl").write_bytes(pickle.dumps(case))


def _subjects(record):
    return [read_value(annotation.value) for annotation in record.annotations if annotation.key == "subject_id"]


def test_child_owns_masked_copy_and_parent_supplies_target(corpus_registry_and_case):
    corpus, registry, cases, _ = corpus_registry_and_case
    with corpus_composed_from_registry(corpus, registry, cases) as child:
        (task,) = child.tasks
        assert task.targets is not None and isinstance(task.targets[0], Record)
        assert _subjects(task.inputs[0]) == ["cgmacros:CGMacros-001"]
        assert _subjects(task.targets[0]) == ["cgmacros:CGMacros-001"]
        assert task.inputs[0].signals[0].to_numpy().tolist()[30:60] == [0] * 30
        assert task.targets[0].signals[0].to_numpy().tolist() == list(range(130, 160))
        assert task.inputs[0].signals[0].metadata["parent_dataset"] == "physionet/cgmacros@1.0.0"
        assert task.inputs[0].metadata["parent_dataset"] == "physionet/cgmacros@1.0.0"
        assert task.inputs[0].metadata["parent_record"] == "cgmacros-CGMacros-001"
        path = store_dataset(child, registry, values_backend=ValuesBackend.ZARR)
    with TimeFReader.open(path) as reader:
        (restored,) = reader.iter_tasks()
        assert restored.inputs[0].signals[0].to_numpy().tolist()[30:60] == [0] * 30
        assert _subjects(restored.inputs[0]) == ["cgmacros:CGMacros-001"]
        assert restored.targets is not None and isinstance(restored.targets[0], Record)
        assert _subjects(restored.targets[0]) == ["cgmacros:CGMacros-001"]


def test_mismatched_benchmark_values_fail_instead_of_using_frozen_values(corpus_registry_and_case):
    corpus, registry, cases, payload = corpus_registry_and_case
    payload["window_df"].loc[0, "Libre GL"] = 999
    _write_case(cases, payload)
    with (
        corpus_composed_from_registry(corpus, registry, cases) as child,
        pytest.raises(TimeNetConnectorError, match="do not reproduce"),
    ):
        child.tasks[0].inputs[0].signals[0].to_arrow()


def test_missing_parent_timestamp_is_rejected(corpus_registry_and_case):
    corpus, registry, cases, payload = corpus_registry_and_case
    payload["window_df"].loc[0, "Timestamp"] = "2024-01-24 00:00:00"
    _write_case(cases, payload)
    with (
        pytest.raises(TimeNetConnectorError, match="absent"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass


def test_mask_cannot_repeat_an_interior_row_and_skip_another(corpus_registry_and_case):
    corpus, registry, cases, payload = corpus_registry_and_case
    indices = list(payload["mask_indices"])
    indices[10] = indices[9]
    payload["mask_indices"] = indices
    _write_case(cases, payload)
    with (
        pytest.raises(TimeNetConnectorError, match="mask_indices"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass


def test_case_of_an_unknown_participant_is_rejected(corpus_registry_and_case):
    corpus, registry, cases, payload = corpus_registry_and_case
    payload["subject_id"] = "CGMacros-999"
    _write_case(cases, payload)
    with (
        pytest.raises(TimeNetConnectorError, match=r"Missing records in physionet/cgmacros@1\.0\.0.*CGMacros-999"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass
