"""The shared path from a published series to stored forecasting tasks."""

from datetime import datetime

import numpy as np
import pyarrow as pa
import pytest

from timenet import TimeNet
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.types import DatasetMetadata, License, MissingReason, MissingValues, TimeInterval, TimeSeriesSpec
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable, rolling_windows


CARD = DatasetMetadata(
    dataset_id="test/forecast", dataset_version="1.0.0", name="Test", description="Test", license=License.MIT
)


def _variable(name: str, *, missing: bool = True) -> ForecastVariable:
    reason = MissingValues(reason=MissingReason.NOT_RECORDED) if missing else None
    return ForecastVariable(name, TimeSeriesSpec(spec_type=name, name=name, unit_value=None, missing=reason), name)


class _Metro(BaseGiftEvalForecastConnector, source_key="metro"):
    TARGETS = (_variable("inflow"), _variable("outflow"))
    PAST_COVARIATES = (_variable("rain"),)
    NATIVE_HORIZON = 24

    def metadata(self):
        return CARD


class _MetroWithTestPeriod(_Metro, source_key="metro"):
    HELD_OUT_STEPS = 10


def _write_metro(folder, inflow, *, item_ids=("station 7",), frequency="15T"):
    channels = pa.list_(pa.list_(pa.float32()), 2)
    n = len(item_ids)
    table = pa.table(
        {
            "item_id": list(item_ids),
            "start": pa.array([datetime(2019, 1, 1, 5, 30)] * n, pa.timestamp("s")),
            "freq": [frequency] * n,
            "target": pa.array([[inflow, inflow + 1000]] * n, channels),
            "past_feat_dynamic_real": pa.array([[inflow * 0]] * n, pa.list_(pa.list_(pa.float32()), 1)),
        }
    )
    folder.mkdir()
    with pa.ipc.new_stream(folder / "data-00000-of-00001.arrow", table.schema) as stream:
        stream.write_table(table)
    # The release has such leftovers beside some shards, with the same rows.
    (folder / "cache-0.arrow").write_bytes((folder / "data-00000-of-00001.arrow").read_bytes())
    return {"shards": folder}


def test_stored_tasks_split_the_recording_at_the_cutoff(tmp_path):
    inflow = np.arange(700, dtype=np.float32)
    inflow[690] = np.nan
    dataset = _Metro().convert(_write_metro(tmp_path / "metro", inflow))
    store_dataset(dataset, tmp_path / "registry")
    with TimeNet(sources=[tmp_path / "registry"]).open("test/forecast") as reader:
        stored = reader.read()
        (record,) = stored.records
        assert sorted(s.name for s in record.walk_signals()) == ["inflow", "outflow", "rain"]
        assert record.metadata == {"item_id": "station 7", "start": "2019-01-01T05:30:00", "frequency": "15T"}
        tasks = [task for task in stored.get_train() if task.metadata["channel"] == "outflow"]

        # The gap at step 690 removes the last rolling future, [684, 700), and the native one, [676, 700).
        assert {task.metadata["view"] for task in tasks} == {"rolling"}
        last = tasks[-1]
        assert last.targets is not None
        future = last.targets[0]
        assert isinstance(last.scope, TimeInterval)
        assert isinstance(future, TimeInterval)
        assert last.scope.time_series is not None
        (signal,) = last.scope.time_series
        assert future.time_series == (signal,)
        np.testing.assert_array_equal(signal.slice(last.scope).to_numpy(), np.arange(1155, 1667))
        np.testing.assert_array_equal(signal.slice(future).to_numpy(), np.arange(1667, 1683))


def test_native_horizon_ends_at_the_last_step(tmp_path):
    dataset = _Metro().convert(_write_metro(tmp_path / "metro", np.arange(100, dtype=np.float32)))
    native = [task for task in dataset.iter_tasks() if task.metadata["view"] == "native_horizon"]
    assert [(task.metadata["channel"], task.metadata["cutoff"]) for task in native] == [("inflow", 76), ("outflow", 76)]


def test_held_out_steps_are_not_stored(tmp_path):
    values = np.arange(100, dtype=np.float32)
    dataset = _MetroWithTestPeriod().convert(_write_metro(tmp_path / "metro", values))
    (record,) = dataset.records
    assert {len(signal.to_numpy()) for signal in record.walk_signals()} == {90}
    assert [task.metadata["cutoff"] for task in dataset.iter_tasks() if task.metadata["horizon"] == 24] == [66, 66]


@pytest.mark.parametrize(
    ("changes", "message"),
    [({"item_ids": ("a", "a")}, "occurs twice"), ({"frequency": "Q"}, "unknown frequency 'Q'")],
)
def test_unexpected_release_content_is_rejected(tmp_path, changes, message):
    files = _write_metro(tmp_path / "metro", np.arange(100, dtype=np.float32), **changes)
    with pytest.raises(TimeNetConnectorError, match=message):
        _Metro().convert(files)


def test_windows_need_observed_values_and_spread_over_the_series():
    values = np.arange(200, dtype=np.float32)
    values[:30] = np.nan
    values[100] = np.nan
    cutoffs = [window.cutoff for window in rolling_windows(values, limit=100)]
    # Cutoffs go back from 184 in steps of 17. [99, 115) holds the gap. The history before 31 has under 16 values.
    assert cutoffs == [48, 65, 82, 116, 133, 150, 167, 184]
    assert [window.cutoff for window in rolling_windows(values, limit=3)] == [48, 133, 184]
    assert [window.cutoff for window in rolling_windows(values, limit=1)] == [184]


def test_windows_with_a_constant_history_are_left_out():
    # A product that starts to sell at step 600, and is sold out from step 610 on.
    sales = np.zeros(1300, dtype=np.float32)
    sales[600:610] = 5
    sales[300] = np.nan
    cutoffs = [window.cutoff for window in rolling_windows(sales, limit=1000)]
    # Cutoffs go back from 1284 in steps of 17. At 604, the history holds the first sales. At 1114 it holds the last
    # ones, from step 602 on, and at 1131 it starts at step 619. A constant future stays.
    assert (min(cutoffs), max(cutoffs)) == (604, 1114)
