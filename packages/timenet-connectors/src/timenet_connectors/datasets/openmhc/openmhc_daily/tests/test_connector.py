import json
from pathlib import Path

import numpy as np
import pyarrow as pa
import pytest

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.openmhc.openmhc_daily import OpenMhcDailyConnector, source_data


REVISION = OpenMhcDailyConnector().metadata().source_revision
HEART_RATE = source_data.CHANNELS.index("hk_watch:HKQuantityTypeIdentifierHeartRate")
ASLEEP = source_data.CHANNELS.index("sleep:asleep")
# Participant a has days 1-2 and 4 (a gap on day 3), participant b one day. Rows are out of order.
DAYS = [("a", "2019-01-02"), ("b", "2019-03-01"), ("a", "2019-01-01"), ("a", "2019-01-04")]


def _day(seed: int) -> np.ndarray:
    values = np.random.default_rng(seed).uniform(0, 5, (len(source_data.CHANNELS), 1440)).astype(np.float32)
    values[HEART_RATE, :10] = np.nan  # no heart rate in the first ten minutes
    values[ASLEEP] = (np.arange(1440) < 420).astype(np.float32)  # asleep until 7:00
    values[ASLEEP, -5:] = np.nan
    return values


def _write_release(
    root: Path,
    *,
    version: str = "full",
    revision: str | None = REVISION,
    days=DAYS,
    splits: str = "sharable_users_seed42_2026.json",
) -> Path:
    """Write a release root in OpenMHC's layout: the marker, a split file, and processed/daily_hf."""
    (root / "splits").mkdir(parents=True)
    (root / "dataset_version.json").write_text(json.dumps({"version": version, "dataset_revision": revision}))
    (root / "splits" / splits).write_text(json.dumps({"train": ["a"], "validation": [], "test": ["b"]}))
    values = [_day(seed) for seed in range(len(days))]
    inner = pa.list_(pa.list_(pa.float32()))
    table = pa.table(
        {
            "values": pa.array([v.tolist() for v in values], type=inner),
            "user_id": [participant for participant, _ in days],
            "date": [day for _, day in days],
            "channel_names": [list(source_data.CHANNELS)] * len(days),
            "total_nonwear_minutes": pa.array([30.0 + i for i in range(len(days))], type=pa.float32()),
        }
    )
    folder = root / source_data.DAILY_DIR
    folder.mkdir(parents=True)
    with pa.ipc.new_stream(folder / "data-00000-of-00001.arrow", table.schema) as writer:
        writer.write_table(table, max_chunksize=2)  # several batches, as in the real release
    (folder / "state.json").write_text(json.dumps({"_data_files": [{"filename": "data-00000-of-00001.arrow"}]}))
    np.save(root / "expected.npy", np.stack(values))
    return root


@pytest.fixture
def release(tmp_path, monkeypatch) -> Path:
    root = _write_release(tmp_path / "release")
    monkeypatch.setenv("OPENMHC_DATA_DIR", str(root))
    monkeypatch.delenv("MHC_DATA_DIR", raising=False)
    return root


def _convert(tmp_path, connector=None):
    connector = connector or OpenMhcDailyConnector()
    return connector.convert(connector.download(tmp_path / "cache"))


def test_one_record_per_run_of_consecutive_days(release, tmp_path):
    records = list(_convert(tmp_path).records)
    assert [(r.metadata["participant"], r.metadata["first_day"]) for r in records] == [
        ("a", "2019-01-01"),
        ("a", "2019-01-04"),
        ("b", "2019-03-01"),
    ]
    first, second, _ = records
    assert first.start_time is second.start_time  # one origin per participant keeps the gap exact
    hr = {s.name: s for s in first.signals}["hk_watch:HKQuantityTypeIdentifierHeartRate"]
    assert hr.n_values == 2 * 1440 and hr.time_axis.period_us == 60_000_000
    later = {s.name: s for s in second.signals}["hk_watch:HKQuantityTypeIdentifierHeartRate"]
    assert later.time_axis.offset_us == 3 * 86_400_000_000


def test_values_keep_openmhc_encoding(release, tmp_path):
    expected = np.load(release / "expected.npy")
    first = next(iter(_convert(tmp_path).records))
    signals = {s.name: s for s in first.signals}
    hr = signals["hk_watch:HKQuantityTypeIdentifierHeartRate"].to_arrow()
    # The run's days in date order: 2019-01-01 is row 2, 2019-01-02 row 0.
    want = np.concatenate([expected[2, HEART_RATE], expected[0, HEART_RATE]])
    assert hr.null_count == 20
    np.testing.assert_array_equal(hr.to_numpy(zero_copy_only=False), want)
    asleep = signals["sleep:asleep"].to_arrow()
    assert asleep.type == pa.bool_() and asleep.null_count == 10
    assert asleep[0].as_py() is True and asleep[600].as_py() is False


def test_sources_group_the_channels_by_device(release, tmp_path):
    first = next(iter(_convert(tmp_path).records))
    assert [(s.name, len(s.signals)) for s in first.sources] == [
        ("iPhone", 3),
        ("Apple Watch", 4),
        ("HealthKit sleep and workouts", 12),
    ]


def test_annotations(release, tmp_path):
    records = list(_convert(tmp_path).records)
    first = records[0]
    by_key = {}
    for annotation in first.annotations:
        by_key.setdefault(annotation.key, []).append(annotation)
    assert by_key["split"][0].value == "train" and by_key["subject_ids"][0].value == ["a"]
    nonwear = [(a.value, a.span.start_us) for a in by_key["nonwear_minutes"]]
    assert nonwear == [(32.0, 0), (30.0, 86_400_000_000)]
    assert [a.value for a in records[2].annotations if a.key == "split"] == ["test"]


def test_needs_a_local_copy(tmp_path, monkeypatch):
    for name in ("OPENMHC_DATA_DIR", "MHC_DATA_DIR"):
        monkeypatch.delenv(name, raising=False)
    with pytest.raises(TimeNetConnectorError, match="data use agreement"):
        OpenMhcDailyConnector().download(tmp_path)


@pytest.mark.parametrize(
    ("version", "revision", "match"), [("xs", REVISION, "not 'full'"), ("full", "2027-01-01T00:00:00Z", "revision")]
)
def test_refuses_another_release(tmp_path, monkeypatch, version, revision, match):
    monkeypatch.setenv("OPENMHC_DATA_DIR", str(_write_release(tmp_path / "r", version=version, revision=revision)))
    with pytest.raises(TimeNetConnectorError, match=match):
        OpenMhcDailyConnector().download(tmp_path / "cache")


def test_duplicate_day_fails(tmp_path, monkeypatch):
    root = _write_release(tmp_path / "r", days=[("a", "2019-01-01"), ("a", "2019-01-01")])
    monkeypatch.setenv("OPENMHC_DATA_DIR", str(root))
    with pytest.raises(TimeNetConnectorError, match="two rows"):
        _convert(tmp_path)
