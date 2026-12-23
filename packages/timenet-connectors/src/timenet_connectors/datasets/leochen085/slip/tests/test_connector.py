"""Small SLIP shards exercise the real Arrow layout and lazy signal reads."""

import hashlib
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import read_value
from timenet_connectors.datasets.leochen085.slip import connector


def _release(root: Path, monkeypatch, missing: list[float]) -> dict[str, Path]:
    meta = root / "meta.csv"
    meta.write_text("Domain,Dataset,Freq,Source\nIoT,dalia,65 Hz,-\nIoT,Capture24,30 Hz,-\n", encoding="utf-8")
    shard = root / "train-00000-of-00001.parquet"
    axes = [[1.0, 0.0], [3.0, 2.0], [5.0, 4.0]]
    signals = [axes, [[9.0, 8.0]], [*axes, missing, *axes[:2]], axes[::-1]]
    pq.write_table(
        pa.table(
            {
                "category": ["IoT", "Synthetic", "IoT", "IoT"],
                "dataset": ["Capture24", "ChatTS", "dalia", "Capture24"],
                "time_series": pa.array(signals, type=pa.list_(pa.list_(pa.float32()))),
                "caption0": ["Descending.", "Yes.", "Noisy.", "Descending again."],
                "caption1": ["Falling."] * 4,
                "caption2": ["Falling."] * 4,
                "caption3": ["Downward."] * 4,
            }
        ),
        shard,
        row_group_size=2,
    )
    files = {"meta.csv": meta, shard.name: shard}
    monkeypatch.setattr(
        connector, "_CHECKSUMS", {k: hashlib.sha256(v.read_bytes()).hexdigest() for k, v in files.items()}
    )
    monkeypatch.setattr(connector, "_EXPECTED_RECORDS", 2)
    return files


def test_filtered_rows_keep_their_source_coordinates_and_captions(tmp_path, monkeypatch):
    files = _release(tmp_path, monkeypatch, [float("nan")] * 2)
    dataset = connector.SlipConnector().convert(files)
    store_dataset(dataset, tmp_path)
    with TimeFReader(open_local_version(tmp_path / "leochen085/slip/2.0.0")) as reader:
        first, last = reader.iter_records()
        assert last.metadata["source_record_id"] == "train-00000-of-00001:3"
        assert not reader.read_tasks()
        assert first.signals[0].to_numpy().tolist() == [1, 0]
        assert last.signals[0].name == "X-axis acceleration"
        assert last.signals[0].to_numpy().tolist() == [5, 4]
        assert [read_value(a.value) for a in last.annotations if a.key.startswith("caption")] == [
            "Descending again.",
            "Falling.",
            "Falling.",
            "Downward.",
        ]


def test_partial_nan_is_not_a_known_dalia_exclusion(tmp_path, monkeypatch):
    files = _release(tmp_path, monkeypatch, [1.0, float("nan")])
    with pytest.raises(TimeNetConnectorError, match="row 2: unexpected non-finite"):
        connector.SlipConnector().convert(files)
