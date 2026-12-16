import json
from pathlib import Path
import shutil
from typing import Any, NamedTuple, cast

import h5py
import numpy as np
import pytest

from timenet.dataset import OrdinalAxis, Record, RegularAxis, TimeFDataset
from timenet.errors import TimeFFormatError, TimeFValidationError, TimeNetConnectorError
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


def _write_signals(path: Path, rows: int = _N_ROWS) -> None:
    """Write the signals file. Only the named rows hold values, so the chunked file stays small."""
    with h5py.File(path, "w") as file:
        file["data_ID"] = np.arange(1, rows + 1, dtype=np.int64)
        values = file.create_dataset("seq_data", shape=(rows, _STEPS, _CHANNELS), dtype=np.float64, chunks=True)
        for row_id in _NAMED_ROWS:
            if row_id <= rows:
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


def test_fault_cause_targets_the_options_of_its_letters_over_a_multi_label_set(dataset):
    tasks = [task for task in dataset.iter_tasks() if task.metadata.get("closed_question") == "fault_cause"]
    targets = {_view(task).rows: _view(task).targets for task in tasks}
    # Published as "a, b, e" and "a".
    assert targets[8435,] == ("HPT efficiency modifier", "LPT efficiency modifier", "LPT flow modifier")
    assert targets[278,] == ("HPT efficiency modifier",)
    label_set = next(task.label_set for task in tasks if isinstance(task, ClassificationTask))
    assert label_set is not None
    assert label_set.multi_label
    assert [label.name for label in label_set.labels] == [
        "HPT efficiency modifier",
        "LPT efficiency modifier",
        "Fan efficiency modifier",
        "HPT flow modifier",
        "LPT flow modifier",
        "Fan flow modifier",
    ]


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


def test_train_pairs_that_repeat_a_test_pair_are_listed(dataset):
    # Train line 2 is a byte copy of test line 0.
    repeats = next(a for a in dataset.annotations if a.key == "test_pairs_in_train")
    assert repeats.value == 15
    assert repeats.metadata["pairs"] == [
        {"source_file": _TRAIN, "source_line": 2, "qa_offset": offset} for offset in range(15)
    ]


def test_a_train_pair_with_another_answer_than_the_test_pair_keeps_its_task(files, tmp_path):
    train = _lines(_TRAIN)
    conversations = [dict(turn) for turn in train[2]["conversations"]]
    conversations[1]["value"] += " It stays steady."
    _write_qa(tmp_path / _TRAIN, [*train[:2], {**train[2], "conversations": conversations}, train[3]])
    views = _views(EngineMTQAConnector().convert(files))
    assert [v.metadata["qa_offset"] for v in views if v.split == "train" and v.metadata["source_line"] == 2] == [0]


def test_a_row_record_holds_the_rows_real_steps_at_1_hz(dataset):
    for row in (20, 278):
        record = _record(dataset, (row,))
        assert [source.name for source in record.sources] == ["N-CMAPSS engine"]
        assert [signal.name for signal in record.signals] == [f"channel_{c:02d}" for c in range(_CHANNELS)]
        assert record.metadata["padded_steps"] == _PADDED.get(row, 0)
        for channel, signal in enumerate(record.signals):
            assert isinstance(signal.time_axis, RegularAxis)
            assert signal.time_axis.period_us == 1_000_000
            np.testing.assert_array_equal(signal.to_numpy(), _values(row)[: _STEPS - _PADDED.get(row, 0), channel])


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
    with pytest.raises(TimeFValidationError, match="expected") as raised:
        EngineMTQAConnector().convert(files)
    assert _TRAIN in str(raised.value)


def test_a_shortened_signals_file_fails_when_read(dataset, tmp_path):
    _write_signals(tmp_path / _SIGNALS, rows=4)
    with pytest.raises(TimeFFormatError, match="cannot read row id"):
        _record(dataset, (8435,)).signals[0].to_numpy()


def test_a_missing_signals_file_fails_when_read(dataset, tmp_path):
    (tmp_path / _SIGNALS).unlink()
    with pytest.raises(TimeFFormatError, match="cannot open the signals file"):
        dataset.records[0].signals[0].to_numpy()


def test_a_row_with_a_nan_fails_when_read(dataset, tmp_path):
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][19, 5, 3] = np.nan
    with pytest.raises(TimeFValidationError, match="row id 20 holds a NaN"):
        _record(dataset, (20,)).signals[0].to_numpy()


def test_a_zero_step_inside_a_row_fails(files, tmp_path):
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][277, 10] = 0
    with pytest.raises(TimeFValidationError, match="row id 278 has a step of 33 zeros before its last real step"):
        EngineMTQAConnector().convert(files)


def test_a_zero_step_inside_an_unpadded_row_fails_when_read(dataset, tmp_path):
    # Conversion reads only the last step of a row that does not end in padding.
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][19, 10] = 0
    with pytest.raises(TimeFValidationError, match="row id 20 has a step of 33 zeros before its last real step"):
        _record(dataset, (20,)).signals[0].to_numpy()


def test_zero_steps_that_end_the_block_of_a_longer_row_fail_when_read(dataset, tmp_path):
    with h5py.File(tmp_path / _SIGNALS, "a") as file:
        file["seq_data"][278, 50:60] = 0
    with pytest.raises(TimeFValidationError, match="row id 279 has a step of 33 zeros before its last real step"):
        _record(dataset, _MULTI_TRAIN).signals[0].to_numpy()


def test_a_missing_qa_file_fails_when_the_tasks_are_read(dataset, tmp_path):
    (tmp_path / _TRAIN).unlink()
    with pytest.raises(TimeNetConnectorError, match=_TRAIN):
        list(dataset.iter_tasks())


def test_a_file_that_is_not_hdf5_fails_with_its_path(files, tmp_path):
    (tmp_path / _SIGNALS).write_bytes(b"not hdf5")
    with pytest.raises(TimeFFormatError, match="cannot open the signals file"):
        EngineMTQAConnector().convert(files)


def _rewrite(path: Path, **datasets: Any) -> None:
    with h5py.File(path, "w") as file:
        for name, value in datasets.items():
            if value is None:
                file.create_group(name)
            else:
                file[name] = value


_IDS = np.arange(1, 4)
_ZEROS = np.zeros((3, _STEPS, _CHANNELS))


@pytest.mark.parametrize(
    ("datasets", "message"),
    [
        ({"data_ID": _IDS, "seq_data": _ZEROS, "extra": 1}, "expected seq_data and data_ID"),
        ({"data_ID": _IDS, "seq_data": np.zeros((3, _STEPS, _CHANNELS - 1))}, r"seq_data is float64 \(3, 600, 32\)"),
        ({"data_ID": _IDS, "seq_data": None}, "seq_data is a Group, not an HDF5 dataset"),
        ({"data_ID": _IDS.astype(np.float64), "seq_data": _ZEROS}, "data_ID is float64"),
        ({"data_ID": np.array([2, 2, 3]), "seq_data": _ZEROS}, "data_ID is not the row ids 1 to 3"),
    ],
    ids=["extra-key", "32-channels", "group", "float-ids", "ids-not-1-to-n"],
)
def test_a_signals_file_with_another_layout_fails(files, tmp_path, datasets, message):
    _rewrite(tmp_path / _SIGNALS, **datasets)
    with pytest.raises(TimeFValidationError, match=message):
        EngineMTQAConnector().convert(files)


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


# In a single-row line, pairs 8 to 14 are the Perception questions: 13 is the fault cause and 14 the
# health state.
@pytest.mark.parametrize(
    ("line", "message"),
    [
        (_with_pair(13, answer="a, g"), r"fault_cause: answer 'a, g' holds letters that are not options: \['g'\]"),
        (_with_pair(14, answer="a, b"), "health_state: answer 'a, b': "),
        (_with_pair(8, value="What is the health status of the fan?\n <ts>"), "unknown stage 2"),
        (_with_pair(14, value=_health_state("Near")), "prints options other than"),
        (_with_pair(14, value=_health_state("Imminent") + " d: Unknown"), "prints options other than"),
        (_with_pair(0, answer=""), "open question has an empty answer"),
        (_with_pair(0, attribute="close"), "stage 1 questions are not 'close'"),
        (_with_pair(0, value="Describe the signal."), "one <ts> marker"),
        (_with(name="4.csv"), "doesn't repeat id"),
        (_with(multi=True, id=["1"] * 10, name=["1.csv"] * 10), "repeats a row"),
        (_with(multi=True, id=["1"] * 9, name=["1.csv"] * 9), "names 9 rows"),
        (_with(id="0278", name="0278.csv"), "not decimal row ids"),
        (_with(id="37670", name="37670.csv"), "past the file's 37669 rows"),
        (_with(conversations=[]), "alternate"),
    ],
)
def test_a_line_that_breaks_a_release_rule_fails_with_its_place(files, tmp_path, line, message):
    _write_qa(tmp_path / _TRAIN, [_lines(_TRAIN)[0], line])
    with pytest.raises(TimeFValidationError, match=message) as raised:
        EngineMTQAConnector().convert(files)
    assert "train_qa.jsonl line 2" in str(raised.value)


def test_a_line_with_another_shape_fails_with_its_place(files, tmp_path):
    _write_qa(tmp_path / _TRAIN, [_lines(_TRAIN)[0], _with(extra=1)])
    with pytest.raises(TimeNetConnectorError, match=f"{_TRAIN}: line 2"):
        EngineMTQAConnector().convert(files)
