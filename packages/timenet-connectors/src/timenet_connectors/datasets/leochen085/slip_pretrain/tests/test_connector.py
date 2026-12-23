"""Offline fixture tests for the ``leochen085/slip-pretrain`` connector."""

from __future__ import annotations

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.dataset import TimeFDataset
from timenet.errors import TimeFValidationError
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import AnswerTask, Split, read_value
from timenet_connectors.datasets.leochen085.slip_pretrain import SlipPretrainConnector


_FIXTURE_ROWS = [
    {
        "category": "Health",
        "dataset": "BIDMC32HR",
        "caption0": "Template heart-rate caption with flat trend and high noise.",
        "caption1": "Paraphrase 1 describing physiological waveform with no discernible trend.",
        "caption2": "Paraphrase 2 noting elevated noise and a steady baseline.",
        "caption3": "Paraphrase 3 summarizing the extended clinical recording.",
        "time_series": [[0.5, 0.55, 0.52, 0.48, 0.51, 0.49]],
    },
    {
        "category": "Energy",
        "dataset": "ETTh1",
        "caption0": "Multivariate transformer load showing periodic daily cycles.",
        "caption1": "Two-channel energy telemetry exhibiting diurnal oscillation.",
        "caption2": "Paired load and temperature readings with regular periodic peaks.",
        "caption3": "Multi-sensor power recording with consistent daily periodicity.",
        "time_series": [
            [1.0, 2.0, 3.0, 2.0, 1.0],
            [10.0, 11.5, 12.0, 11.0, 10.5],
        ],
    },
]


def _write_fixture(tmp_path, rows):
    path = tmp_path / "train-00000-of-00017.parquet"
    pq.write_table(pa.Table.from_pylist(rows), path)
    return {"shard_00": path}


def test_metadata_and_source_pins():
    connector = SlipPretrainConnector()
    card = connector.metadata()
    assert card.dataset_id == "leochen085/slip-pretrain"
    assert str(card.license) == "MIT"
    assert str(card.dataset_version) == "1.0.0"
    assert SlipPretrainConnector.HF_REPO == "leochen085/SlipDataset"
    assert SlipPretrainConnector.SOURCE_REVISION == "e5e4871a9f376ff5377ed16c598e7a84a160664a"
    assert len(SlipPretrainConnector.SOURCE_FILES) == 17


def test_convert_univariate_and_multivariate_rows(tmp_path):
    dataset = SlipPretrainConnector().convert(_write_fixture(tmp_path, _FIXTURE_ROWS))
    assert isinstance(dataset, TimeFDataset)
    assert len(dataset.records) == 2
    assert len(dataset.records[0].sources[0].signals) == 1
    assert len(dataset.records[1].sources[0].signals) == 2
    # 4 caption variants per row, all pointing at the 2 records.
    tasks = [t for t in dataset.tasks if isinstance(t, AnswerTask)]
    assert len(tasks) == 8
    assert all(t.split is Split.TRAIN for t in tasks)
    assert all(t.prompt is None for t in tasks)
    assert {read_value(t.targets[0]) for t in tasks if t.targets is not None} == {
        _FIXTURE_ROWS[i][f"caption{j}"] for i in range(2) for j in range(4)
    }


def test_empty_series_raises_validation_error(tmp_path):
    bad = [dict(_FIXTURE_ROWS[0], time_series=[])]
    with pytest.raises(TimeFValidationError, match="empty time_series"):
        SlipPretrainConnector().convert(_write_fixture(tmp_path, bad))


def test_local_registry_round_trip(tmp_path):
    original = SlipPretrainConnector().convert(_write_fixture(tmp_path, _FIXTURE_ROWS))
    registry = LocalRegistry(tmp_path / "registry")
    registry.put_dataset(original)
    with TimeFReader(open_local_version(registry.root / "leochen085/slip-pretrain/1.0.0")) as reader:
        restored = reader.read()
    assert len(restored.records) == 2
    assert len(restored.tasks) == 8
    assert restored.records[1].sources[0].signals[1].n_values == 5
