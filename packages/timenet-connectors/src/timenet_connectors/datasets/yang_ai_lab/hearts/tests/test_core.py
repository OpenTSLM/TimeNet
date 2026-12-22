import pickle

import numpy as np
import pandas as pd
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeFValidationError, TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, render
from timenet.testing import make_dataset
from timenet.types import ClassificationTask, TimeSeriesSpec, read_value
from timenet.types.references import DatasetRef
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsConnector, HeartsPromptRenderer
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    benchmark_signal_checked_against_original,
    sample_offsets,
    timestamp_positions,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts.records import FrameLayout, frame_record, waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts.release import US_PER_MINUTE, TaskDef, Waveform


_SPEC = TimeSeriesSpec(spec_type="example", name="Example", unit_value=None)


@pytest.mark.parametrize("create_directory", [False, True])
def test_missing_or_empty_expected_task_is_rejected(tmp_path, create_directory):
    directory = "example/task"
    if create_directory:
        (tmp_path / directory).mkdir(parents=True)
    tasks = {directory: TaskDef(ClassificationTask)}
    with pytest.raises(TimeNetConnectorError, match=r"missing|no cases"):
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
    layout = FrameLayout({"value": _SPEC}, ("time",))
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
    with pytest.raises(TimeNetConnectorError, match="absent"):
        timestamp_positions(reference, np.array([built.origin_us + 120_000_000]), origin_us=built.origin_us)
    subject, start = built.record.annotations
    assert read_value(subject.value) == "example:person"
    assert start.key == "recording_start_local"
    assert start.span is None and read_value(start.value) == "2024-01-01T00:00:00.000000"
    assert built.record.start_time.timestamp is None


def test_numeric_time_column_needs_a_declared_unit(tmp_path):
    case = Case("example/task", TaskDef(ClassificationTask), 0, tmp_path / "0.pkl", {"subject_id": "person"})
    frames: dict[tuple[str, ...], pd.DataFrame] = {
        ("window",): pd.DataFrame({"minutes": [0.0, 1.0, 2.5], "value": [7, 8, 9]})
    }
    with_unit = FrameLayout({"value": _SPEC}, ("minutes",), numeric_time_units_us={"minutes": US_PER_MINUTE})
    built = frame_record(case, None, frames, with_unit, subject=case.subject())
    assert sample_offsets(built.record.signals[0]).tolist() == [0, 60_000_000, 150_000_000]
    with pytest.raises(TimeNetConnectorError, match="declares no time unit"):
        frame_record(case, None, frames, FrameLayout({"value": _SPEC}, ("minutes",)), subject=case.subject())


def test_repeated_source_time_cannot_choose_a_reading_silently():
    signal = Signal.from_irregular(
        np.array([1.0, 2.0, 3.0]),
        time_offsets_us=np.array([0, 10, 10]),
        spec=_SPEC,
        name="glucose",
    )
    with pytest.raises(TimeNetConnectorError, match="multiple source readings"):
        timestamp_positions(signal, np.array([110]), origin_us=100)


def test_published_values_are_kept_when_the_original_reproduces_them_within_tolerance():
    axis = RegularAxis.from_rate_hz(1)
    spec = TimeSeriesSpec(spec_type="example", name="Example", dtype="float64", unit_value=None)
    original = Signal(name="reading", data=np.array([1.0, 2.0]), time_axis=axis, spec=spec)
    TimeFDataset(metadata=HeartsConnector().metadata()).add_record(
        Record(sources=(Source(name="Sensor", signals=(original,)),))
    )
    # The published reading differs from the original reading by less than the tolerance.
    published = Signal(name="reading", data=np.array([1.0 + 5e-9, 2.0]), time_axis=axis, spec=spec)
    checked = benchmark_signal_checked_against_original(
        published, original, original.to_arrow, parent=DatasetRef.parse("example/original@1.0.0")
    )
    assert checked.to_numpy().tolist() == [1.0 + 5e-9, 2.0]
    assert checked.metadata == {"parent_dataset": "example/original@1.0.0", "parent_signal": original.id}


def test_pickle_rejects_a_global_outside_the_pinned_release(tmp_path):
    path = tmp_path / "case.pkl"
    path.write_bytes(pickle.dumps({"file": path}))
    with pytest.raises(TimeNetConnectorError, match="pathlib"):
        load_payload(str(path))


def test_comparison_windows_cannot_inherit_another_subject(tmp_path):
    case = Case(
        "example/task", TaskDef(ClassificationTask), 0, tmp_path / "0.pkl", {"A_subject": "one", "subject_id": "two"}
    )
    with pytest.raises(TimeNetConnectorError, match="B_subject"):
        case.subject("B_subject")


def test_benchmark_renderer_rejects_a_task_from_another_dataset():
    foreign_task = make_dataset().tasks[0]
    renderer = HeartsPromptRenderer(signal_renderer=BasicPromptRenderer())
    with pytest.raises(TimeFValidationError, match="HEARTS has no answer format"):
        render(foreign_task, renderer)
