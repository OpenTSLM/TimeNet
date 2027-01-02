import io
from pathlib import Path
import pickle
import zipfile

import numpy as np
import pytest

from timenet.dataset.axis import RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.wesad.wesad import WesadConnector, source_data


SECONDS = 6
E4_START = 1_495_437_000.0  # the E4 clock of the fixture, in Unix seconds
LEAD_IN = 96  # E4 acceleration samples (3 s) recorded before the synchronized recording starts
README = """### Personal information ###
Age: 27
Height (cm): 175
Weight (kg): 80
Gender: male
Dominant hand: right

### Study pre-requisites ###
Did you drink coffee today? NO

### Additional notes ###
{notes}
"""


def _csv(start: float, rate: float, values: np.ndarray) -> str:
    """An E4 CSV file: the start time and the rate repeated per column, then one row per sample."""
    values = values.reshape(len(values), -1)
    head = [
        ", ".join([f"{start:.6f}"] * values.shape[1]),
        ", ".join([f"{rate:.6f}"] * values.shape[1]),
    ]  # as the E4 writes it
    return "\n".join(head + [",".join(f"{v:g}" for v in row) for row in values]) + "\n"


def _write_subject(root: Path, subject_id: str, *, labels: np.ndarray | None = None, notes: str = "-") -> None:
    """Write one subject in the layout of the release, with small, deterministic values."""
    rng = np.random.default_rng(int(subject_id[1:]))
    n_chest = source_data.CHEST_RATE_HZ * SECONDS
    if labels is None:
        # Two seconds transient, two of baseline, two of stress.
        labels = np.repeat(np.array([0, 1, 2]), n_chest // 3)
    raw_acc = rng.integers(-64, 64, size=(LEAD_IN + 32 * SECONDS, 3)).astype(np.float64)
    payload = {
        "subject": subject_id,
        "label": labels,
        "signal": {
            "chest": {
                "ACC": rng.normal(0, 0.1, (n_chest, 3)),
                **{name: rng.normal(0, 1, (n_chest, 1)) for name in ("ECG", "EDA", "EMG", "Resp", "Temp")},
            },
            "wrist": {
                "ACC": raw_acc[LEAD_IN:],
                "BVP": rng.normal(0, 50, (64 * SECONDS, 1)),
                "EDA": rng.normal(1, 0.1, (4 * SECONDS, 1)),
                "TEMP": rng.normal(33, 0.1, (4 * SECONDS, 1)),
            },
        },
    }
    folder = root / subject_id
    folder.mkdir(parents=True)
    with (folder / f"{subject_id}.pkl").open("wb") as handle:
        pickle.dump(payload, handle)
    (folder / f"{subject_id}_readme.txt").write_text(README.format(notes=notes))
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("ACC.csv", _csv(E4_START, 32, raw_acc))
        # Heart rate starts 1 s before the synchronized recording and runs 2 s past its end.
        zf.writestr("HR.csv", _csv(E4_START + 2.25, 1, np.arange(60, 60 + SECONDS + 3, dtype=np.float64)))
    (folder / f"{subject_id}_E4_Data.zip").write_bytes(archive.getvalue())


@pytest.fixture
def release(tmp_path, monkeypatch) -> Path:
    monkeypatch.setattr(source_data, "SUBJECTS", ("S2", "S3"))
    _write_subject(tmp_path, "S2", notes="The RespiBAN temperature sensor was not fully attached.")
    _write_subject(tmp_path, "S3")
    return tmp_path


def _period_us(signal) -> float:
    axis = signal.time_axis
    assert isinstance(axis, RegularAxis)
    return float(axis.period_us)


def _annotations(owner, key):
    return [a for a in owner.annotations if a.key == key]


def test_one_record_per_subject_at_native_rates(release):
    dataset = WesadConnector().convert(release)
    records = list(dataset.records)
    assert [r.metadata["subject"] for r in records] == ["S2", "S3"]

    record = records[0]
    chest, wrist = record.sources
    assert (chest.name, wrist.name) == ("RespiBAN Professional", "Empatica E4")
    rates = {(s.name, source.name): _period_us(s) for source in (chest, wrist) for s in source.signals}
    assert rates["ecg", chest.name] == pytest.approx(1_000_000 / 700)
    assert rates["acc_x", wrist.name] == pytest.approx(1_000_000 / 32)
    assert rates["bvp", wrist.name] == pytest.approx(1_000_000 / 64)
    assert rates["eda", wrist.name] == pytest.approx(1_000_000 / 4)
    lengths = {(s.name, source.name): s.n_values for source in (chest, wrist) for s in source.signals}
    assert lengths["ecg", chest.name] == 700 * SECONDS and lengths["acc_z", wrist.name] == 32 * SECONDS
    # The span ends with the heart rate's last window, 0.25 s after the chest (see the heart rate test).
    assert record.time_span is not None and record.time_span.end_us == SECONDS * 1_000_000 + 250_000


def test_wrist_acceleration_is_in_g(release):
    record = next(iter(WesadConnector().convert(release).records))
    wrist = {s.name: s for s in record.sources[1].signals}
    payload = source_data.read_pickle(source_data.Subject("S2", release / "S2"))
    expected = (payload["signal"]["wrist"]["ACC"][:, 0] / 64).astype(np.float32)
    np.testing.assert_array_equal(wrist["acc_x"].to_arrow().to_numpy(), expected)


def test_record_starts_at_the_located_e4_time(release):
    record = next(iter(WesadConnector().convert(release).records))
    assert record.start_time.timestamp == round((E4_START + LEAD_IN / 32) * 1_000_000)


def test_heart_rate_is_cut_to_the_recording(release):
    record = next(iter(WesadConnector().convert(release).records))
    hr = {s.name: s for s in record.sources[1].signals}["hr"]
    # HR.csv starts 0.75 s before the recording, as the real files start off the second: the first kept
    # sample is the second one, at 0.25 s, and the last is the last one that starts inside the recording.
    assert isinstance(hr.time_axis, RegularAxis) and hr.time_axis.offset_us == 250_000
    np.testing.assert_array_equal(hr.to_arrow().to_numpy(), np.arange(61, 61 + SECONDS, dtype=np.float32))
    # Its window ends 0.25 s after the chest recording, and the Record's span covers it.
    assert record.time_span is not None
    assert record.time_span.end_us == SECONDS * 1_000_000 + 250_000
    assert _annotations(hr, "derived")[0].value is True


def test_conditions_are_intervals_and_transients_are_left_out(release):
    record = next(iter(WesadConnector().convert(release).records))
    conditions = [(a.value, a.span.start_us, a.span.end_us) for a in _annotations(record, "condition")]
    assert conditions == [("baseline", 2_000_000, 4_000_000), ("stress", 4_000_000, 6_000_000)]


def test_subject_information(release):
    records = list(WesadConnector().convert(release).records)
    first = {a.key: a.value for a in records[0].annotations if a.key != "condition"}
    assert first["subject_ids"] == ["S2"] and first["age"] == 27 and first["gender"] == "male"
    assert first["dominant_hand"] == "right" and "temperature sensor" in str(first["data_quality_notes"])
    assert not _annotations(records[1], "data_quality_notes")  # "-" means no notes


def test_unknown_label_code_fails(tmp_path, monkeypatch):
    monkeypatch.setattr(source_data, "SUBJECTS", ("S2",))
    _write_subject(tmp_path, "S2", labels=np.full(700 * SECONDS, 9))
    with pytest.raises(TimeNetConnectorError, match="unknown WESAD protocol label codes"):
        WesadConnector().convert(tmp_path)


def test_missing_subject_file_fails(release):
    (release / "S3" / "S3_E4_Data.zip").unlink()
    with pytest.raises(TimeNetConnectorError, match="lacks"):
        source_data.find_subjects(release)
