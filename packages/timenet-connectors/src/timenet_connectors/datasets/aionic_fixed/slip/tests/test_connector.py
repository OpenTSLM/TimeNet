"""Small SLIP shards exercise the real Arrow layout and lazy signal reads."""

from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import read_value
from timenet_connectors.datasets.aionic_fixed.slip import connector


NAN = float("nan")
AXES = [[1.0, 0.0], [3.0, 2.0], [5.0, 4.0]]


def _release(root: Path, missing: list[float]) -> dict[str, Path]:
    """Two row groups with one window of each kind that is excluded, between two windows that are kept."""
    meta = root / "meta.csv"
    meta.write_text(
        "Domain,Dataset,Freq,Source,patch_size\nIoT,dalia,65 Hz, -,16\nIoT,Capture24,30 Hz, -,15\nWeb,Web Traffic,Daily,url,16\n",
        encoding="utf-8",
    )
    windows = [AXES, [[9.0, 8.0]], [*AXES, missing, *AXES[:2]], [[0.0, 0.0]], AXES[::-1]]
    table = pa.table(
        {
            "category": ["IoT", "Synthetic", "IoT", "Web", "IoT"],
            "dataset": ["Capture24", "ChatTS", "dalia", "Web Traffic", "Capture24"],
            "time_series": pa.array(windows, type=pa.list_(pa.list_(pa.float32()))),
            "caption0": ["Descending.", "Yes.", "Noisy.", "Flat.", "Descending again."],
            "caption1": ["Falling."] * 5,
            "caption2": ["Falling."] * 5,
            "caption3": ["Downward."] * 5,
        }
    )
    pq.write_table(table, root / "train-00000-of-00001.parquet", row_group_size=3)
    return {"meta": meta, "shards": root}


def test_kept_windows_have_their_source_row_and_samples_across_row_groups(tmp_path, monkeypatch):
    monkeypatch.setattr(connector, "_EXPECTED_RECORDS", 2)
    monkeypatch.setattr(connector, "_EXPECTED_EXCLUSIONS", dict.fromkeys(connector.Exclusion, 1))
    store_dataset(connector.SlipConnector().convert(_release(tmp_path, [NAN, NAN])), tmp_path)
    with TimeFReader(open_local_version(tmp_path / "aionic-fixed/slip/1.0.0")) as reader:
        first, last = reader.iter_records()
        assert not reader.read_tasks()
        assert first.metadata["source_record_id"] == "train-00000-of-00001:0"
        assert first.signals[0].to_numpy().tolist() == [1, 0]
        assert last.metadata["source_record_id"] == "train-00000-of-00001:4"
        assert last.signals[0].name == "X-axis acceleration"
        assert last.signals[0].to_numpy().tolist() == [5, 4]
        assert {a.key: read_value(a.value) for a in last.annotations} == {
            "source_dataset": "Capture24",
            "domain": "IoT",
            "source_rate": "30 Hz",
            "caption0": "Descending again.",
            "caption1": "Falling.",
            "caption2": "Falling.",
            "caption3": "Downward.",
        }


def test_a_channel_with_some_missing_samples_stops_the_build(tmp_path):
    with pytest.raises(TimeNetConnectorError, match="train-00000-of-00001:2: a channel has some samples"):
        connector.SlipConnector().convert(_release(tmp_path, [1.0, NAN]))
