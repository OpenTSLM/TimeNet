import pickle

import numpy as np
import pandas as pd
import pytest

from timenet.dataset import Signal
from timenet.errors import TimeFFormatError
from timenet.types import ClassificationTask, TimeSeriesSpec, read_value
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import sample_offsets, timestamp_positions
from timenet_connectors.datasets.yang_ai_lab.hearts_core.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import FrameLayout, frame_record, waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import TaskDef, Waveform


@pytest.mark.parametrize("create_directory", [False, True])
def test_missing_or_empty_expected_task_is_rejected(tmp_path, create_directory):
    directory = "example/task"
    if create_directory:
        (tmp_path / directory).mkdir(parents=True)
    tasks = {directory: TaskDef(ClassificationTask)}
    with pytest.raises(TimeFFormatError, match=r"missing|no cases"):
        tuple(iter_cases(tmp_path, tasks))


def test_waveform_record_annotates_corpus_qualified_subject(tmp_path):
    case = Case("example/task", TaskDef(ClassificationTask), 0, tmp_path / "0.pkl", {"audio": np.array([0.0, 0.5])})
    record = waveform_record(case, Waveform(("audio",), rate=16000), subject="person")
    assert (
        next(read_value(annotation.value) for annotation in record.annotations if annotation.key == "subject_id")
        == "example:person"
    )


def test_record_aligns_gapped_and_regular_sources_without_inventing_utc(tmp_path):
    case = Case("example/task", TaskDef(ClassificationTask), 0, tmp_path / "0.pkl", {"subject_id": "person"})
    layout = FrameLayout({"value": TimeSeriesSpec(spec_type="example", name="Example", unit_value=None)}, ("time",))
    frames: dict[tuple[str, ...], pd.DataFrame] = {
        ("window",): pd.DataFrame({"time": ["2024-01-01 00:01", "2024-01-01 00:02"], "value": [7, 8]}),
        ("reference",): pd.DataFrame(
            {"time": ["2024-01-01 00:00", "2024-01-01 00:01", "2024-01-01 00:03"], "value": [3, 5, 6]}
        ),
    }
    built = frame_record(case, None, frames, layout, subject=case.subject())
    channels = {source.name: source.signals[0] for source in built.record.sources}
    assert sample_offsets(channels["window"]).tolist() == [60_000_000, 120_000_000]
    reference = channels["reference"]
    timestamps = built.origin_us + np.array([180_000_000, 0, 60_000_000])
    assert timestamp_positions(reference, timestamps, origin_us=built.origin_us).tolist() == [2, 0, 1]
    with pytest.raises(TimeFFormatError, match="absent"):
        timestamp_positions(reference, np.array([built.origin_us + 120_000_000]), origin_us=built.origin_us)
    subject, start = built.record.annotations
    assert read_value(subject.value) == "example:person"
    assert start.key == "recording_start_local"
    assert start.span is None and read_value(start.value) == "2024-01-01T00:00:00.000000"
    assert built.record.start_time.timestamp is None


def test_repeated_source_time_cannot_choose_a_reading_silently():
    signal = Signal.from_irregular(
        np.array([1.0, 2.0, 3.0]),
        time_offsets_us=np.array([0, 10, 10]),
        spec=TimeSeriesSpec(spec_type="example", name="Example", unit_value=None),
        name="glucose",
    )
    with pytest.raises(TimeFFormatError, match="multiple source readings"):
        timestamp_positions(signal, np.array([110]), origin_us=100)


def test_pickle_rejects_a_global_outside_the_pinned_release(tmp_path):
    path = tmp_path / "case.pkl"
    path.write_bytes(pickle.dumps({"file": path}))
    with pytest.raises(TimeFFormatError, match="pathlib"):
        load_payload(str(path))


def test_comparison_windows_cannot_inherit_another_subject(tmp_path):
    case = Case(
        "example/task", TaskDef(ClassificationTask), 0, tmp_path / "0.pkl", {"A_subject": "one", "subject_id": "two"}
    )
    with pytest.raises(TimeFFormatError, match="B_subject"):
        case.subject("B_subject")
