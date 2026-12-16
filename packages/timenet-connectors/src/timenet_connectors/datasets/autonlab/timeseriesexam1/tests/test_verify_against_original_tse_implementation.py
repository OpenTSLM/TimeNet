"""Compare reopened TimeNet tasks with the original TimeSeriesExam authors' baseline.

CI uses the offline fixture. The connector's AGENTS.md explains how to compare all 746 questions locally.
"""

from hashlib import sha256
import json
import os
from pathlib import Path

from huggingface_hub import hf_hub_download
import numpy as np
import pyarrow.parquet as pq
import pytest

from timenet.prompts import BasicPromptRenderer, SignalPart, TextPart, render
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import ClassificationTask, Split, read_value
from timenet_connectors.datasets.autonlab.timeseriesexam1 import TimeSeriesExam1Connector, TimeSeriesExamPromptRenderer

from .original_timeseriesexam import TimeSeriesQADataset


_SERIES_COLUMNS = ("ts", "ts1", "ts2")


def _assert_task_matches_source(task: ClassificationTask, row: dict) -> None:
    question_id = row["id"]
    assert task.split == Split.TEST, question_id
    assert read_value(task.prompt) == row["question"], question_id
    assert task.label_set.ordered and not task.label_set.multi_label, question_id
    assert task.label_set.names == tuple(row["options"]), question_id
    assert task.targets is not None
    assert [read_value(target) for target in task.targets] == [row["answer"]], question_id
    metadata_keys = row.keys() - {"question", "options", "answer", *_SERIES_COLUMNS}
    assert task.metadata == {key: row[key] for key in metadata_keys}, question_id

    roles = [column for column in _SERIES_COLUMNS if row[column] is not None]
    assert [record.metadata["role"] for record in task.inputs] == roles, question_id
    for record, role in zip(task.inputs, roles, strict=True):
        assert record.metadata["row_id"] == question_id
        (signal,) = record.signals
        actual = signal.to_numpy()
        expected = np.asarray(row[role], dtype=np.float64)
        assert actual.dtype == expected.dtype, (question_id, role)
        assert actual.shape == expected.shape, (question_id, role)
        assert actual.tobytes() == expected.tobytes(), (question_id, role)


def _render_exam_question(task: ClassificationTask) -> str:
    renderer = TimeSeriesExamPromptRenderer(signal_renderer=BasicPromptRenderer())
    rendered = render(task, renderer)
    *signals, question = rendered.input
    assert len(signals) == len(task.inputs)
    assert all(isinstance(part, SignalPart) for part in signals)
    assert isinstance(question, TextPart)
    assert not rendered.target
    return question.text


def _assert_verbatim_round_trip(source: Path, original_questions: list[dict], tmp_path: Path) -> None:
    reference = TimeSeriesQADataset(original_questions, add_concepts=False, add_question_hint=False, add_examples=False)
    rows = pq.read_table(source).to_pylist()
    dataset = TimeSeriesExam1Connector().convert({"test": source})
    version = dataset.write(path=tmp_path / "out")
    with TimeFReader(open_local_version(version)) as reader:
        stored = reader.read()
        assert len(stored.tasks) == len(rows) == len(reference)
        assert len(stored.records) == sum(row[key] is not None for row in rows for key in _SERIES_COLUMNS)
        for index, (task, row) in enumerate(zip(stored.tasks, rows, strict=True)):
            assert isinstance(task, ClassificationTask)
            _assert_task_matches_source(task, row)
            original = reference[index]
            assert original["id"] == row["id"]
            assert _render_exam_question(task) == original["query"], f"TimeSeriesExam question {original['id']}"


def test_fixture_round_trips_verbatim(tmp_path: Path) -> None:
    source = Path(__file__).parent / "fixtures" / "test.parquet"
    _assert_verbatim_round_trip(source, pq.read_table(source).to_pylist(), tmp_path)


def test_published_exam_round_trips_verbatim(tmp_path: Path) -> None:
    cache = os.environ.get("TIMESERIESEXAM_TEST_CACHE")
    if cache is None:
        pytest.skip("Set TIMESERIESEXAM_TEST_CACHE to a download directory to check all 746 questions.")

    # The authors consume the original JSON. TimeNet independently converts the published Parquet.
    connector = TimeSeriesExam1Connector()
    original = hf_hub_download(
        repo_id=connector.HF_REPO,
        repo_type="dataset",
        revision=connector.SOURCE_REVISION,
        filename="qa_dataset.json",
        cache_dir=cache,
    )
    questions = json.loads(Path(original).read_bytes())
    assert len(questions) == 746
    source = connector.download(Path(cache))["test"]
    assert sha256(source.read_bytes()).hexdigest() == "6225f4d7fd551c81bcdfc1484a5a30b42aa4a82d3c4ab2c2d8a08c348518c923"
    _assert_verbatim_round_trip(source, questions, tmp_path)
