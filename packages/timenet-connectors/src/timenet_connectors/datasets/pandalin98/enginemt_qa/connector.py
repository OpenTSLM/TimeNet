"""Convert EngineMT-QA files into records and tasks.

Single-row questions use one row. Multi-row questions join the first 60 steps of each of 10 rows, as the
authors' model reads them.
"""

from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from enum import Enum, IntEnum, StrEnum, unique
from functools import lru_cache, partial
import logging
from pathlib import Path
import re
import string
from typing import ClassVar, Literal, NamedTuple

import h5py
from jaxtyping import Bool, Float64
import numpy as np
import pyarrow as pa
from pydantic import BaseModel, ConfigDict, Field

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.dataset.axis import TimeAxis
from timenet.errors import TimeFFormatError, TimeFValidationError
from timenet.json import JsonValue
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    Label,
    LabelSet,
    MissingReason,
    MissingValues,
    Split,
    Task,
    TimeSeriesSpec,
)
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


_LOGGER = logging.getLogger(__name__)

_N_STEPS = 600
_N_CHANNELS = 33
"""The number of channels in the published signals file. The paper says 32."""
_ROW_SHAPE = (_N_STEPS, _N_CHANNELS)
_SEQ_DATA = "seq_data"
"""The HDF5 dataset name for values shaped ``(rows, steps, channels)``."""
_DATA_ID = "data_ID"
"""The HDF5 dataset name for row ids, where row ``i`` has id ``i + 1``."""
_SOURCE_NAME = "N-CMAPSS engine"
_CHANNELS = tuple(f"channel_{index:02d}" for index in range(_N_CHANNELS))
"""The release names no channel, so the names number them in source order."""
# A published row id: a decimal number with no sign and no leading zero, such as "278".
_ROW_ID = re.compile(r"[1-9][0-9]*")
# One printed option of a closed question: its letter, then its text, such as "a: Health\n".
_OPTION = re.compile(r"([a-z]):\s+([^\n]+)\n")

# The row Record of a single-row question.
_SAMPLE_RATE_HZ = 1
"""The sample rate in hertz for each 600-point, 10-minute row."""
_ROW_SPEC = TimeSeriesSpec(spec_type="enginemt_qa_channel", name="Engine signal", unit_value=None, dtype="float64")
_ROW_AXIS = RegularAxis.from_rate_hz(_SAMPLE_RATE_HZ)

# The joined Record of a multi-row question.
_MULTI_ROWS = 10
"""The number of rows in a multi-row question."""
_STEPS_PER_ROW = _N_STEPS // _MULTI_ROWS
"""The number of steps taken from each row for a multi-row question."""
_JOINED_SPEC = TimeSeriesSpec(
    spec_type="enginemt_qa_joined_channel",
    name="Engine signal, first 60 steps of each of 10 rows",
    unit_value=None,
    dtype="float64",
    missing=MissingValues(
        reason=MissingReason.ALIGNMENT_PADDING,
        description="The flight ended within the first 60 steps of a row, and the release filled the rest with zeros.",
    ),
)
_JOINED_AXIS = OrdinalAxis()
"""The 10 blocks are not one continuous recording, so the joined steps have an order but no clock."""


@unique
class _MetadataKey(StrEnum):
    """Keys of the Record metadata and the task metadata."""

    ROW_ID = "row_id"
    ROW_IDS = "row_ids"
    PADDED_STEPS = "padded_steps"
    STEPS_PER_ROW = "steps_per_row"
    SOURCE_FILE = "source_file"
    SOURCE_LINE = "source_line"
    QA_OFFSET = "qa_offset"
    STAGE = "stage"
    CLOSED_QUESTION = "closed_question"


@unique
class _AnnotationKey(StrEnum):
    """Keys of the dataset annotations that list the pairs without a task."""

    UNLABELLED_PAIRS = "unlabelled_pairs"
    TEST_PAIRS_IN_TRAIN = "test_pairs_in_train"


@unique
class _SourceFile(StrEnum):
    """The signal file and the training and test question files."""

    SIGNALS = "signals"
    TRAIN = "train"
    TEST = "test"

    @property
    def file_name(self) -> str:
        """The file name in the Hugging Face repository."""
        return "time_series_data.h5" if self is _SourceFile.SIGNALS else f"{self.value}_qa.jsonl"

    @property
    def task_split(self) -> Split:
        """The training or test split for the question file."""
        return Split(self.value)


_QUESTION_ANSWER_SOURCE_FILES = (_SourceFile.TRAIN, _SourceFile.TEST)


@unique
class _QuestionStage(IntEnum):
    """The four question stages in the release."""

    UNDERSTANDING = 1
    PERCEPTION = 2
    REASONING = 3
    DECISION_MAKING = 4

    @property
    def is_closed(self) -> bool:
        """Whether the stage uses questions with fixed answer options."""
        return self in {_QuestionStage.PERCEPTION, _QuestionStage.REASONING}

    @property
    def is_multi_row(self) -> bool:
        """Whether the stage uses questions about 10 rows."""
        return self in {_QuestionStage.REASONING, _QuestionStage.DECISION_MAKING}


def _build_label_set(name: str, options: Sequence[str], *, multi_label: bool = False) -> LabelSet:
    """Build a label set of the option texts in published order, so a label's letter is its place: ``a`` first."""
    labels = [Label(name=option) for option in options]
    return LabelSet(labels, multi_label=multi_label, annotations=[Annotation("name", value=name)])


def _published_letters(label_set: LabelSet) -> dict[str, str]:
    """Map each published letter of a label set to its label name, from ``a`` for the first label."""
    return dict(zip(string.ascii_lowercase, (label.name for label in label_set.labels), strict=False))


_COMPONENT_HEALTH = _build_label_set("component_health", ("Health", "Fault"))
_FAULT_CAUSE = _build_label_set(
    "fault_cause",
    (
        "HPT efficiency modifier",
        "LPT efficiency modifier",
        "Fan efficiency modifier",
        "HPT flow modifier",
        "LPT flow modifier",
        "Fan flow modifier",
    ),
    # The authors' answers list every cause that applies, such as "a, b, e".
    multi_label=True,
)
_HEALTH_STATE = _build_label_set("health_state", ("Operating Normally", "Abnormal Degradation", "Imminent Failure"))
_ENGINE_CONDITION = _build_label_set(
    "engine_condition",
    ("Good Condition", "Moderate Condition", "Poor Condition", "Bad Condition", "Extremely Poor Condition"),
)
_FAILURE_PROBABILITY = _build_label_set("failure_probability", ("1%-10%", "10%-30%", "30%-50%", "50%-70%", "70%-100%"))


class _ClosedSpec(NamedTuple):
    stage: _QuestionStage
    label_set: LabelSet
    stem: str
    """The question text before the ``?``."""


_REASONING_STEM = (
    "Given the time series signal <ts>, by perceiving the engine signal across 10 cycles to reflect different "
    "health states and performing temporal inference to predict the health decline trend, "
)
_ONE_CYCLE = "of the given engine signal in one cycle"


def _health_spec(component: str) -> _ClosedSpec:
    return _ClosedSpec(
        _QuestionStage.PERCEPTION, _COMPONENT_HEALTH, f"What is the health status of {component} {_ONE_CYCLE}"
    )


def _prints_options(options: str, label_set: LabelSet) -> bool:
    """Check whether text contains only a ``<ts>`` marker and the expected options."""
    rest = _OPTION.sub("", options).replace("<ts>", "")
    return not rest.strip() and _OPTION.findall(options) == list(_published_letters(label_set).items())


@unique
class _ClosedQuestion(Enum):
    """A question with a fixed stem and answer options. Its lowercase name is its ``closed_question`` metadata."""

    _value_: _ClosedSpec

    FAN_HEALTH = _health_spec("fan")
    LPC_HEALTH = _health_spec("LPC")
    HPC_HEALTH = _health_spec("HPC")
    HPT_HEALTH = _health_spec("HPT")
    LPT_HEALTH = _health_spec("LPT")
    FAULT_CAUSE = _ClosedSpec(
        _QuestionStage.PERCEPTION,
        _FAULT_CAUSE,
        f"Was the timing issue in the operation {_ONE_CYCLE} caused by efficiency or flow problems",
    )
    HEALTH_STATE = _ClosedSpec(
        _QuestionStage.PERCEPTION, _HEALTH_STATE, f"What is the potential health state {_ONE_CYCLE}"
    )
    ENGINE_CONDITION = _ClosedSpec(
        _QuestionStage.REASONING, _ENGINE_CONDITION, _REASONING_STEM + "what is the qualitative condition of the engine"
    )
    FAILURE_PROBABILITY = _ClosedSpec(
        _QuestionStage.REASONING,
        _FAILURE_PROBABILITY,
        _REASONING_STEM + "what is the probability range of engine failure",
    )

    def __str__(self) -> str:
        return self.name.lower()

    @property
    def stage(self) -> _QuestionStage:
        """The stage of the question."""
        return self.value.stage

    @property
    def label_set(self) -> LabelSet:
        """The label set for the question's answer options."""
        return self.value.label_set

    @classmethod
    def of(cls, stage: _QuestionStage, text: str) -> "_ClosedQuestion":
        """Identify a closed question from its stage, stem and options."""
        stem, _, options = text.partition("?")
        question = _BY_STEM.get(stem)
        if question is None or question.stage is not stage:
            raise ValueError(f"unknown stage {stage} closed question {text[:80]!r}")
        if not _prints_options(options, question.label_set):
            raise ValueError(f"{question} prints options other than its label set's: {options!r}")
        return question

    def parse_answer(self, answer: str) -> tuple[str, ...]:
        """Parse a published answer, such as ``a, b, e``, into the label names of its letters, in published order."""
        names_by_letter = _published_letters(self.label_set)
        letters = answer.split(", ")
        unknown = [letter for letter in letters if letter not in names_by_letter]
        if unknown:
            raise ValueError(f"{self}: answer {answer!r} holds letters that are not options: {unknown}")
        names = tuple(names_by_letter[letter] for letter in letters)
        try:
            self.label_set.check_targets(names)
        except TimeFValidationError as exc:
            raise ValueError(f"{self}: answer {answer!r}: {exc}") from exc
        return names


_BY_STEM = {question.value.stem: question for question in _ClosedQuestion}


class _FileCounts(NamedTuple):
    """The expected line and pair counts for a question file."""

    lines: int
    pairs: Mapping[_QuestionStage, int]
    """The pair count for each stage, including empty answers."""
    unlabelled: Mapping[_ClosedQuestion, int]
    """The count of empty answers for each closed question with missing answers."""


class _SourceLocation(NamedTuple):
    """The location of a published question and answer pair."""

    source_file: _SourceFile
    line: int
    """The zero-based line number in the file."""
    offset: int
    """The zero-based pair index within the line."""

    @property
    def metadata(self) -> dict[str, JsonValue]:
        """The source file, line number and pair index, under the names that the authors' evaluation uses."""
        return {
            _MetadataKey.SOURCE_FILE: self.source_file.file_name,
            _MetadataKey.SOURCE_LINE: self.line,
            _MetadataKey.QA_OFFSET: self.offset,
        }


@dataclass(frozen=True)
class _QuestionAnswerPair:
    """A published question, its answer and its row ids."""

    location: _SourceLocation
    rows: tuple[int, ...]
    """The row ids in published order, with one or ten ids per question."""
    stage: _QuestionStage
    question: str
    """The published question text, including its ``<ts>`` marker."""
    answer: str
    """The published answer text or option letters."""
    closed: _ClosedQuestion | None
    """The closed question type, or ``None`` for an open question."""
    targets: tuple[str, ...]
    """The label names of a closed answer, in published order. Empty for an open question or an empty answer."""

    @property
    def prompt(self) -> str:
        """The question for the task: a closed question loses its options, which its label set holds."""
        if self.closed is None:
            return self.question
        stem, _, options = self.question.partition("?")
        return f"{stem}? <ts>" if "<ts>" in options else f"{stem}?"

    @property
    def missing_label(self) -> _ClosedQuestion | None:
        """The closed question type if its answer is empty, or ``None`` otherwise."""
        return None if self.answer else self.closed

    @property
    def has_label(self) -> bool:
        """Whether the pair has an answer label."""
        return self.missing_label is None

    @property
    def content(self) -> tuple[tuple[int, ...], str, str]:
        """The row ids, question and answer, equal for a train pair that repeats a test pair."""
        return self.rows, self.question, self.answer

    def task(self, record: Record) -> AnswerTask | ClassificationTask:
        """Build the task of a labelled pair over the Record of its rows: an answer task or a classification task."""
        metadata = self.location.metadata | {_MetadataKey.STAGE: self.stage.value}
        split = self.location.source_file.task_split
        if self.closed is None:
            return AnswerTask(
                inputs=(record,), prompt=self.prompt, targets=(self.answer,), split=split, metadata=metadata
            )
        else:
            return ClassificationTask(
                inputs=(record,),
                prompt=self.prompt,
                targets=self.targets,
                label_set=self.closed.label_set,
                split=split,
                metadata=metadata | {_MetadataKey.CLOSED_QUESTION: str(self.closed)},
            )


class _ConversationTurn(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)


class _QuestionTurn(_ConversationTurn):
    role: Literal["human"] = Field(alias="from")
    stage: Literal["1", "2", "3", "4"]
    attribute: Literal["open", "close"]
    value: str


class _AnswerTurn(_ConversationTurn):
    role: Literal["gpt"] = Field(alias="from")
    value: str


class _QuestionFileLine(DataRow):
    """A question file line with row ids, file names and alternating question and answer turns."""

    model_config = ConfigDict(extra="forbid", strict=True)

    id: str | list[str]
    name: str | list[str]
    conversations: list[_QuestionTurn | _AnswerTurn]


def _parse_row_ids(line: _QuestionFileLine, n_rows: int) -> tuple[int, ...]:
    """Read the one or ten row ids of a line, in published order, and check that its file names repeat them."""
    is_list = isinstance(line.id, list)
    ids = line.id if is_list else [line.id]
    names = line.name if isinstance(line.name, list) else [line.name]
    if isinstance(line.name, list) != is_list or names != [f"{i}.csv" for i in ids]:
        raise ValueError(f"name {line.name!r} doesn't repeat id {line.id!r}")
    if not all(_ROW_ID.fullmatch(i) for i in ids):
        raise ValueError(f"id {line.id!r} is not decimal row ids")
    row_ids = tuple(int(i) for i in ids)
    if is_list and len(row_ids) != _MULTI_ROWS:
        raise ValueError(f"a multi-row id names {len(row_ids)} rows, not {_MULTI_ROWS}")
    if len(set(row_ids)) != len(row_ids):
        raise ValueError(f"id {line.id!r} repeats a row")
    if max(row_ids) > n_rows:
        raise ValueError(f"id {line.id!r} names a row past the file's {n_rows} rows")
    return row_ids


def _parse_question_answer_pair(
    location: _SourceLocation, row_ids: tuple[int, ...], question: object, answer: object
) -> _QuestionAnswerPair:
    """Validate a question and answer against their stage and row count."""
    if not isinstance(question, _QuestionTurn) or not isinstance(answer, _AnswerTurn):
        raise ValueError("conversations must alternate a human question and a gpt answer")
    stage = _QuestionStage(int(question.stage))
    if (question.attribute == "close") != stage.is_closed:
        raise ValueError(f"stage {stage} questions are not {question.attribute!r}")
    if (len(row_ids) > 1) != stage.is_multi_row:
        raise ValueError(f"a stage {stage} question names {len(row_ids)} rows")
    text, reply = question.value, answer.value
    if not text.strip() or text.count("<ts>") != 1:
        raise ValueError("a question must hold one <ts> marker")
    closed = _ClosedQuestion.of(stage, text) if stage.is_closed else None
    if closed is None and not reply.strip():
        raise ValueError("an open question has an empty answer")
    # Parse here, so a malformed answer fails the read and not the task stream.
    targets = closed.parse_answer(reply) if closed is not None and reply else ()
    return _QuestionAnswerPair(location, row_ids, stage, text, reply, closed, targets)


@dataclass(frozen=True)
class _QuestionAnswerFile:
    """A question file and the number of signal rows it can reference."""

    path: Path
    source_file: _SourceFile
    n_rows: int

    def lines(self) -> Iterator[tuple[int, list[_QuestionAnswerPair]]]:
        """Yield each line's zero-based number and its pairs, empty answers included, in file order."""
        for number, line in enumerate(JsonlDataReader(self.path, _QuestionFileLine).iter_rows()):
            try:
                yield number, self._line_pairs(number, line)
            except ValueError as exc:
                raise TimeFValidationError(f"{self.source_file.file_name} line {number + 1}: {exc}") from exc

    def _line_pairs(self, number: int, line: _QuestionFileLine) -> list[_QuestionAnswerPair]:
        """Parse a line into question and answer pairs, in published order."""
        row_ids = _parse_row_ids(line, self.n_rows)
        turns = line.conversations
        if not turns or len(turns) % 2:
            raise ValueError("conversations must alternate a human question and a gpt answer")
        pairs = []
        for offset in range(len(turns) // 2):
            try:
                pairs.append(
                    _parse_question_answer_pair(
                        _SourceLocation(self.source_file, number, offset), row_ids, *turns[2 * offset : 2 * offset + 2]
                    )
                )
            except ValueError as exc:
                raise ValueError(f"pair {offset}: {exc}") from exc
        return pairs


def _open_signals(path: Path) -> h5py.File:
    """Open the signals file as a context manager for reading."""
    try:
        return h5py.File(path, "r")
    except OSError as exc:
        raise TimeFFormatError(f"{path}: cannot open the signals file: {exc}") from exc


def _check_layout(path: Path) -> int:
    """Validate the signals file's datasets, shapes, data types and row ids and return the number of signal rows."""
    with _open_signals(path) as file:
        if set(file) != {_SEQ_DATA, _DATA_ID}:
            raise TimeFValidationError(f"{path}: expected {_SEQ_DATA} and {_DATA_ID}, got {sorted(file)}")
        values, ids = file[_SEQ_DATA], file[_DATA_ID]
        for name, node in ((_SEQ_DATA, values), (_DATA_ID, ids)):
            if not isinstance(node, h5py.Dataset):
                raise TimeFValidationError(f"{path}: {name} is a {type(node).__name__}, not an HDF5 dataset")
        if values.shape is None or values.shape[1:] != _ROW_SHAPE or values.dtype != np.float64:
            raise TimeFValidationError(f"{path}: {_SEQ_DATA} is {values.dtype} {values.shape}")
        n_rows = values.shape[0]
        if ids.shape != (n_rows,) or not np.issubdtype(ids.dtype, np.integer):
            raise TimeFValidationError(f"{path}: {_DATA_ID} is {ids.dtype} {ids.shape}, not {n_rows} integer ids")
        try:
            published_ids = ids[:]
        except OSError as exc:
            raise TimeFFormatError(f"{path}: cannot read {_DATA_ID}: {exc}") from exc
        if not np.array_equal(published_ids, np.arange(1, n_rows + 1)):
            raise TimeFValidationError(f"{path}: {_DATA_ID} is not the row ids 1 to {n_rows}")
    return n_rows


def _read(file: h5py.File, path: Path, row_id: int, steps: slice) -> Float64[np.ndarray, "steps 33"]:
    """Read the values of some steps of one row, and check that they are finite."""
    try:
        values = np.asarray(file[_SEQ_DATA][row_id - 1, steps], dtype=np.float64)
    except (KeyError, IndexError, ValueError, OSError) as exc:
        raise TimeFFormatError(f"{path}: cannot read row id {row_id}: {exc}") from exc
    if not np.isfinite(values).all():
        raise TimeFValidationError(f"{path}: row id {row_id} holds a NaN or an infinite value")
    return values


def _real_steps(values: Float64[np.ndarray, "steps 33"], where: str) -> int:
    """Count row steps before trailing zero padding."""
    real = ~(values == 0).all(axis=1)
    if not real.any():
        raise TimeFValidationError(f"{where} holds only zeros")
    n_real = int(np.flatnonzero(real)[-1]) + 1
    if not real[:n_real].all():
        raise TimeFValidationError(f"{where} has a step of 33 zeros before its last real step")
    return n_real


def _row_lengths(path: Path, rows: Iterable[int]) -> dict[int, int]:
    """Find each row's length without trailing zero padding."""
    lengths = {}
    with _open_signals(path) as file:
        for row in sorted(rows):
            last = _read(file, path, row, slice(_N_STEPS - 1, _N_STEPS))
            if (last == 0).all():
                lengths[row] = _real_steps(_read(file, path, row, slice(None)), f"{path}: row id {row}")
            else:
                lengths[row] = _N_STEPS
    return lengths


class _SignalsReader:
    """Read rows of the signals file for lazy signals, caching the last row or group for its 33 signals."""

    def __init__(self, path: Path, lengths: Mapping[int, int]) -> None:
        self._path = path
        self._lengths = lengths
        self._row = lru_cache(maxsize=1)(self._read_row)
        self._joined = lru_cache(maxsize=1)(self._read_joined)

    def read_row_channel(self, row_id: int, channel: int) -> pa.Array:
        """Read one channel of a row without trailing zero padding."""
        return pa.array(self._row(row_id)[:, channel], type=pa.float64())

    def read_joined_channel(self, rows: tuple[int, ...], channel: int) -> pa.Array:
        """Read one channel of the joined rows: 600 values with nulls at padded steps."""
        values, missing = self._joined(rows)
        return pa.array(values[:, channel], mask=missing, type=pa.float64())

    def _read_row(self, row_id: int) -> Float64[np.ndarray, "steps 33"]:
        with _open_signals(self._path) as file:
            values = _read(file, self._path, row_id, slice(None))
        # Conversion reads only the last step of an unpadded row, so a zero step inside it fails here.
        _real_steps(values, f"{self._path}: row id {row_id}")
        return values[: self._lengths[row_id]]

    def _read_joined(self, rows: tuple[int, ...]) -> tuple[Float64[np.ndarray, "600 33"], Bool[np.ndarray, " 600"]]:
        blocks = []
        with _open_signals(self._path) as file:
            for row in rows:
                values = _read(file, self._path, row, slice(0, _STEPS_PER_ROW))
                n_real, where = min(self._lengths[row], _STEPS_PER_ROW), f"{self._path}: row id {row}"
                # Zero steps that end the block of a longer row lie inside that row.
                if _real_steps(values[:n_real], where) != n_real:
                    raise TimeFValidationError(f"{where} has a step of 33 zeros before its last real step")
                blocks.append(values)
        missing = np.concatenate([_block_missing(self._lengths[row]) for row in rows])
        return np.concatenate(blocks), missing


def _block_missing(length: int) -> Bool[np.ndarray, " 60"]:
    """Mark padding within the first 60 steps of a row."""
    return np.arange(_STEPS_PER_ROW) >= length


def _source(
    spec: TimeSeriesSpec, axis: TimeAxis, n_values: int, null_count: int, read_channel: Callable[[int], pa.Array]
) -> Source:
    """Build the engine Source: 33 lazy signals, each loaded by ``read_channel`` with its channel index."""
    signals = tuple(
        Signal.from_loader(
            name=name,
            spec=spec,
            time_axis=axis,
            n_values=n_values,
            null_count=null_count,
            loader=partial(read_channel, channel),
        )
        for channel, name in enumerate(_CHANNELS)
    )
    return Source(_SOURCE_NAME, signals=signals)


def _row_record(row_id: int, length: int, reader: _SignalsReader) -> Record:
    """Build the Record of one row: 33 lazy signals at 1 Hz."""
    source = _source(_ROW_SPEC, _ROW_AXIS, length, 0, partial(reader.read_row_channel, row_id))
    metadata: dict[str, JsonValue] = {_MetadataKey.ROW_ID: row_id, _MetadataKey.PADDED_STEPS: _N_STEPS - length}
    return Record(sources=[source], metadata=metadata)


def _joined_record(rows: tuple[int, ...], lengths: Mapping[int, int], reader: _SignalsReader) -> Record:
    """Build a Record by joining the first 60 steps of each of 10 rows."""
    null_count = int(sum(_block_missing(lengths[row]).sum() for row in rows))
    source = _source(_JOINED_SPEC, _JOINED_AXIS, _N_STEPS, null_count, partial(reader.read_joined_channel, rows))
    metadata: dict[str, JsonValue] = {_MetadataKey.ROW_IDS: list(rows), _MetadataKey.STEPS_PER_ROW: _STEPS_PER_ROW}
    return Record(sources=[source], metadata=metadata)


@dataclass
class _QuestionAnswerSummary:
    """The rows that the labelled pairs name, and the pairs that get no task."""

    single_rows: set[int] = field(default_factory=set)
    """The row ids referenced by labelled single-row pairs."""
    row_groups: dict[tuple[int, ...], None] = field(default_factory=dict)
    """The row groups referenced by labelled multi-row pairs, in first-seen order."""
    unlabelled: list[_SourceLocation] = field(default_factory=list)
    """The locations of closed questions with empty answers."""
    test_pairs_in_train: list[_SourceLocation] = field(default_factory=list)
    """The locations of labelled training pairs that repeat test pairs."""


def _summarize_question_answer_files(
    question_answer_files: Sequence[_QuestionAnswerFile], counts: Mapping[_SourceFile, _FileCounts]
) -> _QuestionAnswerSummary:
    """Validate question file counts and collect rows, missing labels and duplicates."""
    summary = _QuestionAnswerSummary()
    labelled: dict[_SourceFile, list[tuple[tuple[tuple[int, ...], str, str], _SourceLocation]]] = {}
    for question_answer_file in question_answer_files:
        contents: list[tuple[tuple[tuple[int, ...], str, str], _SourceLocation]] = []
        pairs: Counter[_QuestionStage] = Counter()
        unlabelled: Counter[_ClosedQuestion] = Counter()
        n_lines = 0
        for _, line_pairs in question_answer_file.lines():
            n_lines += 1
            for pair in line_pairs:
                pairs[pair.stage] += 1
                question = pair.missing_label
                if question is not None:
                    summary.unlabelled.append(pair.location)
                    unlabelled[question] += 1
                    continue
                contents.append((pair.content, pair.location))
                if pair.stage.is_multi_row:
                    summary.row_groups[pair.rows] = None
                else:
                    summary.single_rows.update(pair.rows)
        found = _FileCounts(n_lines, dict(pairs), dict(unlabelled))
        if found != counts[question_answer_file.source_file]:
            raise TimeFValidationError(
                f"{question_answer_file.path}: expected {counts[question_answer_file.source_file]}, found {found}"
            )
        labelled[question_answer_file.source_file] = contents
    test_contents = {content for content, _ in labelled[_SourceFile.TEST]}
    summary.test_pairs_in_train = [
        location for content, location in labelled[_SourceFile.TRAIN] if content in test_contents
    ]
    if summary.unlabelled:
        _LOGGER.warning("%d closed pairs have an empty answer and get no task", len(summary.unlabelled))
    if summary.test_pairs_in_train:
        _LOGGER.warning("%d train pairs repeat a test pair and get no task", len(summary.test_pairs_in_train))
    return summary


def _locations_annotation(key: _AnnotationKey, locations: Sequence[_SourceLocation], description: str) -> Annotation:
    pairs: list[JsonValue] = [location.metadata for location in locations]
    return Annotation(key, value=len(locations), description=description, metadata={"pairs": pairs})


class EngineMTQAConnector(
    BaseHuggingFaceConnector,
    hf_repo="pandalin98/EngineMT-QA",
    source_revision="ea2051a15512212976c22c1a075ec549c7d48eef",
    source_files={source_file.value: source_file.file_name for source_file in _SourceFile},
):
    """Build EngineMT-QA from a fixed version of its Hugging Face files."""

    # Counted on the pinned files. They match the authors' README: 101,565 train and 42,477 test pairs.
    SOURCE_COUNTS: ClassVar[Mapping[_SourceFile, _FileCounts]] = {
        _SourceFile.TRAIN: _FileCounts(
            lines=13_291,
            pairs={
                _QuestionStage.UNDERSTANDING: 41_128,
                _QuestionStage.PERCEPTION: 35_987,
                _QuestionStage.REASONING: 16_300,
                _QuestionStage.DECISION_MAKING: 8_150,
            },
            unlabelled={_ClosedQuestion.FAULT_CAUSE: 1_054, _ClosedQuestion.HEALTH_STATE: 215},
        ),
        _SourceFile.TEST: _FileCounts(
            lines=5_539,
            pairs={
                _QuestionStage.UNDERSTANDING: 17_240,
                _QuestionStage.PERCEPTION: 15_085,
                _QuestionStage.REASONING: 6_768,
                _QuestionStage.DECISION_MAKING: 3_384,
            },
            unlabelled={_ClosedQuestion.FAULT_CAUSE: 422, _ClosedQuestion.HEALTH_STATE: 78},
        ),
    }

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Convert the downloaded files into lazy Records and a stream of tasks."""
        signals_path = files[_SourceFile.SIGNALS]
        n_rows = _check_layout(signals_path)
        question_answer_files = [
            _QuestionAnswerFile(files[source_file], source_file, n_rows)
            for source_file in _QUESTION_ANSWER_SOURCE_FILES
        ]
        summary = _summarize_question_answer_files(question_answer_files, self.SOURCE_COUNTS)
        grouped_rows = {row for rows in summary.row_groups for row in rows}
        lengths = _row_lengths(signals_path, summary.single_rows | grouped_rows)
        reader = _SignalsReader(signals_path, lengths)
        records: dict[tuple[int, ...], Record] = {
            (row,): _row_record(row, lengths[row], reader) for row in sorted(summary.single_rows)
        }
        records |= {rows: _joined_record(rows, lengths, reader) for rows in summary.row_groups}

        annotations = [
            _locations_annotation(
                _AnnotationKey.UNLABELLED_PAIRS,
                summary.unlabelled,
                "How many closed pairs have an empty published answer. They are missing labels and have no task.",
            ),
            _locations_annotation(
                _AnnotationKey.TEST_PAIRS_IN_TRAIN,
                summary.test_pairs_in_train,
                "How many train pairs repeat a test pair with the same rows, question and answer. They have no task.",
            ),
        ]
        dataset = TimeFDataset(metadata=self.metadata(), annotations=annotations)
        for record in records.values():
            dataset.add_record(record)

        left_out = set(summary.test_pairs_in_train)

        def tasks() -> Iterator[Task]:
            for question_answer_file in question_answer_files:
                for _, line_pairs in question_answer_file.lines():
                    for pair in line_pairs:
                        if pair.has_label and pair.location not in left_out:
                            yield pair.task(records[pair.rows])

        dataset.set_task_stream((AnswerTask, ClassificationTask), tasks)
        return dataset


CONNECTOR = EngineMTQAConnector
