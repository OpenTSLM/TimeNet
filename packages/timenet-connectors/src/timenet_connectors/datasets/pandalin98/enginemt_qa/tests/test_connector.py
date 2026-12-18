import json
from pathlib import Path
import shutil
from typing import Any, NamedTuple, cast

import h5py
import numpy as np
import pytest

from timenet.dataset import OrdinalAxis, Record, RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import AnswerTask, ClassificationTask, MissingReason, Task
from timenet.types.text import read_value
from timenet_connectors.datasets.pandalin98.enginemt_qa import EngineMTQAConnector, connector as connector_module
from timenet_connectors.datasets.pandalin98.enginemt_qa.connector import (
    _ClosedQuestion,
    _FileCounts,
    _QuestionStage,
    _SourceFile,
)


_FIXTURES = Path(__file__).parent / "fixtures"
_TRAIN, _TEST, _SIGNALS = "train_qa.jsonl", "test_qa.jsonl", "time_series_data.h5"
_STEPS = 600
_CHANNELS = 33
_N_ROWS = 37_669
"""The largest row id that a fixture line names, so the fixture file has just enough rows."""
_SINGLE_ROWS = [278, 8435, 20, 37669]
"""The single rows in the order that the fixture lines first name them: train lines 0 to 2, then test line 2."""
_MULTI_TRAIN = (279, 287, 295, 305, 310, 319, 327, 335, 340, 346)
_MULTI_TEST = (279, 287, 295, 304, 309, 319, 326, 334, 339, 346)
_NAMED_ROWS = sorted({*_SINGLE_ROWS, *_MULTI_TRAIN, *_MULTI_TEST})
_PADDED = {278: 100, 287: 560}
"""Rows whose flight ends inside them: the trailing steps the release fills with zeros. Row 287 keeps 40 steps,
fewer than the 60 that a multi-row question takes."""

# See tests/README.md for where each fixture line comes from.
_COUNTS = {
    _SourceFile.TRAIN: _FileCounts(
        lines=4,
        pairs={
            _QuestionStage.UNDERSTANDING: 24,
            _QuestionStage.PERCEPTION: 21,
            _QuestionStage.REASONING: 2,
            _QuestionStage.DECISION_MAKING: 1,
        },
        unlabelled={_ClosedQuestion.HEALTH_STATE: 1},
    ),
    _SourceFile.TEST: _FileCounts(
        lines=3,
        pairs={
            _QuestionStage.UNDERSTANDING: 16,
            _QuestionStage.PERCEPTION: 14,
            _QuestionStage.REASONING: 2,
            _QuestionStage.DECISION_MAKING: 1,
        },
        unlabelled={_ClosedQuestion.FAULT_CAUSE: 1},
    ),
}


def _values(row_id: int) -> np.ndarray:
    """Every value names its row, step and channel, so a misplaced value can't pass."""
    steps = np.arange(_STEPS, dtype=np.float64)[:, None]
    channels = np.arange(_CHANNELS, dtype=np.float64)[None, :]
    values = row_id * 1000 + steps + channels / 100 + 0.5
    values[_STEPS - _PADDED.get(row_id, 0) :] = 0
    return values


def _write_signals(path: Path) -> None:
    """Write the signals file. Only the named rows hold values, so the file of one chunk per row stays small."""
    with h5py.File(path, "w") as file:
        file["data_ID"] = np.arange(1, _N_ROWS + 1, dtype=np.int64)
        values = file.create_dataset(
            "seq_data", shape=(_N_ROWS, _STEPS, _CHANNELS), dtype=np.float64, chunks=(1, _STEPS, _CHANNELS)
        )
        for row_id in _NAMED_ROWS:
            values[row_id - 1] = _values(row_id)


def _lines(name: str) -> list[dict[str, Any]]:
    return [json.loads(line) for line in (_FIXTURES / name).read_text(encoding="utf-8").splitlines()]


def _write_qa(path: Path, lines: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(line) + "\n" for line in lines), encoding="utf-8")


@pytest.fixture(autouse=True)
def _fixture_counts(monkeypatch):
    monkeypatch.setattr(connector_module, "_SOURCE_COUNTS", _COUNTS)


@pytest.fixture
def files(tmp_path) -> dict[str, Path]:
    """The release in ``tmp_path``: real QA lines and synthetic signals."""
    _write_signals(tmp_path / _SIGNALS)
    for name in (_TRAIN, _TEST):
        shutil.copyfile(_FIXTURES / name, tmp_path / name)
    return {part: tmp_path / name for part, name in EngineMTQAConnector.SOURCE_FILES.items()}


@pytest.fixture
def dataset(files) -> TimeFDataset:
    return EngineMTQAConnector().convert(files)


def _rows(record: Record) -> tuple[int, ...]:
    rows = record.metadata["row_ids"] if "row_ids" in record.metadata else [record.metadata["row_id"]]
    assert isinstance(rows, list) and all(isinstance(row, int) for row in rows)
    return tuple(cast(list[int], rows))


def _record(dataset: TimeFDataset, rows: tuple[int, ...]) -> Record:
    return next(record for record in dataset.records if _rows(record) == rows)


def _label_set_name(task: Task) -> str | None:
    if not isinstance(task, ClassificationTask) or task.label_set is None:
        return None
    return next(str(read_value(a.value)) for a in task.label_set.annotations if a.key == "name")


class _View(NamedTuple):
    """A task as plain values."""

    kind: str
    split: str
    rows: tuple[int, ...]
    prompt: str
    targets: tuple[str, ...]
    label_set: str | None
    metadata: dict[str, Any]


def _view(task: Task) -> _View:
    assert isinstance(task, AnswerTask | ClassificationTask)
    assert task.split is not None
    (record,) = task.inputs
    return _View(
        kind=type(task).__name__,
        split=task.split.value,
        rows=_rows(record),
        prompt=str(read_value(task.prompt)),
        targets=tuple(str(read_value(target)) for target in task.targets or ()),
        label_set=_label_set_name(task),
        metadata=dict(task.metadata),
    )


def _views(dataset: TimeFDataset) -> list[_View]:
    return [_view(task) for task in dataset.iter_tasks()]


def _find(views: list[_View], split: str, line: int, offset: int) -> _View:
    return next(
        view
        for view in views
        if view.split == split and view.metadata["source_line"] == line and view.metadata["qa_offset"] == offset
    )


def _joined(rows: tuple[int, ...], channel: int) -> list[float | None]:
    """The authors' input for one channel: the first 60 steps of each row, with padding as None."""
    blocks = [_values(row)[:60, channel].tolist() for row in rows]
    return [
        None if row in _PADDED and step >= _STEPS - _PADDED[row] else value
        for row, block in zip(rows, blocks, strict=True)
        for step, value in enumerate(block)
    ]


def test_converts_the_fixture(dataset):
    # One Record per single row, then one per 10-row list, in first-seen order. Row 20 is named in both files.
    assert [_rows(record) for record in dataset.records] == [(row,) for row in _SINGLE_ROWS] + [
        _MULTI_TRAIN,
        _MULTI_TEST,
    ]
    views = _views(dataset)
    # Per single-row line: 8 answer and 7 classification tasks, less one for an empty answer.
    # Per multi-row line: 2 classification tasks and 1 answer task. Train line 2 repeats test line 0
    # and has none.
    single = ["AnswerTask"] * 8 + ["ClassificationTask"] * 7
    train = single[:-1] + single + ["ClassificationTask"] * 2 + ["AnswerTask"]
    test = single + ["ClassificationTask"] * 2 + ["AnswerTask"] + single[:-2] + single[-1:]
    assert [view.kind for view in views] == train + test
    assert [view.split for view in views] == ["train"] * len(train) + ["test"] * len(test)


def test_closed_questions_keep_their_place_and_label_set(dataset):
    view = _find(_views(dataset), "train", line=1, offset=13)
    assert view == _View(
        kind="ClassificationTask",
        split="train",
        rows=(8435,),
        prompt=(
            "Was the timing issue in the operation of the given engine signal in one cycle caused by efficiency "
            "or flow problems? <ts>"
        ),
        targets=("HPT efficiency modifier", "LPT efficiency modifier", "LPT flow modifier"),
        label_set="fault_cause",
        metadata={
            "source_file": _TRAIN,
            "source_line": 1,
            "qa_offset": 13,
            "stage": 2,
            "closed_question": "fault_cause",
        },
    )
    health = _find(_views(dataset), "train", line=0, offset=8)
    assert (health.label_set, health.metadata["closed_question"]) == ("component_health", "fan_health")


def test_open_questions_keep_the_published_text(dataset):
    lines = _lines(_TEST)
    view = _find(_views(dataset), "test", line=1, offset=2)
    assert view == _View(
        kind="AnswerTask",
        split="test",
        rows=_MULTI_TEST,
        prompt=lines[1]["conversations"][4]["value"],
        targets=(lines[1]["conversations"][5]["value"],),
        label_set=None,
        metadata={"source_file": _TEST, "source_line": 1, "qa_offset": 2, "stage": 4},
    )


def test_a_joined_record_keeps_the_published_row_order(files, tmp_path):
    rows = (346, 279, 340, 287, 335, 295, 327, 305, 319, 310)
    line = _with(multi=True, id=[str(row) for row in rows], name=[f"{row}.csv" for row in rows])
    _write_qa(tmp_path / _TRAIN, [*_lines(_TRAIN)[:3], line])
    record = _record(EngineMTQAConnector().convert(files), rows)
    assert record.signals[0].to_arrow().to_pylist() == _joined(rows, 0)


def test_empty_closed_answers_get_no_task_and_are_listed(dataset):
    views = _views(dataset)
    with pytest.raises(StopIteration):
        _find(views, "train", line=0, offset=14)
    with pytest.raises(StopIteration):
        _find(views, "test", line=2, offset=13)
    unlabelled = next(a for a in dataset.annotations if a.key == "unlabelled_pairs")
    assert unlabelled.value == 2
    assert unlabelled.metadata["pairs"] == [
        {"source_file": _TRAIN, "source_line": 0, "qa_offset": 14},
        {"source_file": _TEST, "source_line": 2, "qa_offset": 13},
    ]


def test_train_lines_that_copy_a_test_line_are_listed(dataset):
    # Train line 2 is a byte copy of test line 0.
    copies = next(a for a in dataset.annotations if a.key == "test_lines_in_train")
    assert copies.value == 1
    assert copies.metadata == {"source_file": _TRAIN, "source_lines": [2]}


def test_a_train_line_with_one_other_answer_than_the_test_line_keeps_its_tasks(files, tmp_path):
    train = _lines(_TRAIN)
    conversations = [dict(turn) for turn in train[2]["conversations"]]
    conversations[1]["value"] += " It stays steady."
    _write_qa(tmp_path / _TRAIN, [*train[:2], {**train[2], "conversations": conversations}, train[3]])
    views = _views(EngineMTQAConnector().convert(files))
    offsets = [v.metadata["qa_offset"] for v in views if v.split == "train" and v.metadata["source_line"] == 2]
    assert offsets == list(range(15))


def test_a_row_record_holds_600_steps_at_1_hz_with_padding_as_null(dataset):
    for row in (20, 278):
        record = _record(dataset, (row,))
        assert [source.name for source in record.sources] == ["N-CMAPSS engine"]
        assert [signal.name for signal in record.signals] == [f"channel_{c:02d}" for c in range(_CHANNELS)]
        n_real = _STEPS - _PADDED.get(row, 0)
        for channel, signal in enumerate(record.signals):
            assert isinstance(signal.time_axis, RegularAxis)
            assert signal.time_axis.period_us == 1_000_000
            assert signal.spec.missing is not None and signal.spec.missing.reason is MissingReason.ALIGNMENT_PADDING
            assert signal.to_arrow().to_pylist() == [*_values(row)[:n_real, channel], *[None] * (_STEPS - n_real)]
            assert signal.null_count == _STEPS - n_real


def test_a_joined_record_holds_the_first_60_steps_of_each_row_with_padding_as_null(dataset):
    record = _record(dataset, _MULTI_TRAIN)
    assert record.metadata["steps_per_row"] == 60
    for channel, signal in enumerate(record.signals):
        assert isinstance(signal.time_axis, OrdinalAxis)
        assert signal.spec.missing is not None and signal.spec.missing.reason is MissingReason.ALIGNMENT_PADDING
        assert signal.to_arrow().to_pylist() == _joined(_MULTI_TRAIN, channel)
        assert signal.null_count == 20


def test_storage_round_trip_keeps_every_task_and_value(dataset, tmp_path):
    registry = LocalRegistry(tmp_path / "registry")
    registry.put_dataset(dataset)
    with TimeFReader(open_local_version(registry.root / "pandalin98/enginemt-qa/2.0.0")) as reader:
        restored = reader.read()
    assert _views(restored) == _views(dataset)
    for original, record in zip(dataset.records, restored.records, strict=True):
        assert record.metadata == original.metadata
        for before, after in zip(original.signals, record.signals, strict=True):
            assert after.to_arrow().equals(before.to_arrow())
            assert after.null_count == before.null_count


def test_a_qa_file_with_other_counts_fails(files, tmp_path):
    _write_qa(tmp_path / _TRAIN, _lines(_TRAIN)[:-1])
    with pytest.raises(TimeNetConnectorError, match="expected") as raised:
        EngineMTQAConnector().convert(files)
    assert _TRAIN in str(raised.value)


def test_a_missing_signals_file_fails_when_read(dataset, tmp_path):
    (tmp_path / _SIGNALS).unlink()
    with pytest.raises(TimeNetConnectorError, match="cannot open the signals file"):
        dataset.records[0].signals[0].to_numpy()


def test_a_row_with_a_nan_fails_when_read(dataset, tmp_path):
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][19, 5, 3] = np.nan
    with pytest.raises(TimeNetConnectorError, match="row id 20 holds a NaN"):
        _record(dataset, (20,)).signals[0].to_numpy()


def test_a_zero_step_inside_an_unpadded_row_fails_when_read(dataset, tmp_path):
    # Conversion reads only the last step of a row that does not end in padding.
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][19, 10] = 0
    with pytest.raises(TimeNetConnectorError, match="row id 20 has a step of 33 zeros before its last real step"):
        _record(dataset, (20,)).signals[0].to_numpy()


def test_zero_steps_that_end_the_block_of_a_longer_row_fail_when_read(dataset, tmp_path):
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][278, 50:60] = 0
    with pytest.raises(TimeNetConnectorError, match="row id 279 has a step of 33 zeros before its last real step"):
        _record(dataset, _MULTI_TRAIN).signals[0].to_numpy()


# Without these checks, the build would silently read the wrong rows or drop a channel.
@pytest.mark.parametrize(
    ("ids", "n_channels", "message"),
    [
        ([2, 2, 3], _CHANNELS, "data_ID is not the row ids 1 to 3"),
        ([1, 2, 3], _CHANNELS + 1, r"seq_data is float64 \(3, 600, 34\)"),
    ],
    ids=["ids-not-1-to-n", "34-channels"],
)
def test_a_signals_file_with_another_layout_fails(files, tmp_path, ids, n_channels, message):
    with h5py.File(tmp_path / _SIGNALS, "w") as file:
        file["data_ID"] = np.array(ids)
        file["seq_data"] = np.zeros((3, _STEPS, n_channels))
    with pytest.raises(TimeNetConnectorError, match=message):
        EngineMTQAConnector().convert(files)


def test_a_missing_qa_file_fails_when_the_tasks_are_read(dataset, tmp_path):
    (tmp_path / _TRAIN).unlink()
    with pytest.raises(TimeNetConnectorError, match=_TRAIN):
        list(dataset.iter_tasks())


def _with_pair(offset: int, **changes: Any) -> dict[str, Any]:
    """Train line 0 with one pair changed: ``answer`` sets the answer, other keys the question."""
    line = _lines(_TRAIN)[0]
    conversations = [dict(turn) for turn in line["conversations"]]
    question, answer = conversations[2 * offset], conversations[2 * offset + 1]
    answer["value"] = changes.pop("answer", answer["value"])
    question.update(changes)
    return {**line, "conversations": conversations}


def _with(**changes: Any) -> dict[str, Any]:
    """A train line with its own keys changed: the multi-row line 3 if ``multi``, else line 0."""
    line = _lines(_TRAIN)[3 if changes.pop("multi", False) else 0]
    return {**line, **changes}


def _health_state(text: str) -> str:
    return _lines(_TRAIN)[0]["conversations"][28]["value"].replace("Imminent", text)


# In a single-row line, pair 0 is an open question and pair 14 is the health state.
@pytest.mark.parametrize(
    ("line", "message"),
    [
        (_with_pair(14, value=_health_state("Near")), "prints options other than"),
        (_with_pair(14, value=_health_state("Imminent") + " d: Unknown"), "prints options other than"),
        # Pair 8 asks about the fan and pair 9 about the LPC. A second fan question leaves the LPC unasked.
        (_with_pair(9, value=_lines(_TRAIN)[0]["conversations"][16]["value"]), "asks .*'fan_health', 'fan_health'"),
        (_with_pair(0, answer=""), "open question has an empty answer"),
        (_with_pair(0, value="Describe the signal."), "one <ts> marker"),
        (_with(name="4.csv"), "doesn't repeat id"),
        (_with(multi=True, id=["1"] * 10, name=["1.csv"] * 10), "repeats a row"),
        # Row id 0 would read the last row of the file.
        (_with(id="0", name="0.csv"), "not decimal row ids"),
    ],
)
def test_a_line_that_breaks_a_release_rule_fails_with_its_place(files, tmp_path, line, message):
    _write_qa(tmp_path / _TRAIN, [_lines(_TRAIN)[0], line])
    with pytest.raises(TimeNetConnectorError, match=message) as raised:
        EngineMTQAConnector().convert(files)
    assert "train_qa.jsonl line 2" in str(raised.value)
