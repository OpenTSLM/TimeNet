"""Convert EngineMT-QA files into records and tasks.

Single-row questions use one row. Multi-row questions join the first 60 steps of each of 10 rows, as the
authors' model reads them.
"""

from collections import Counter
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from enum import IntEnum, StrEnum, unique
from functools import lru_cache, partial
import hashlib
import json
import logging
from pathlib import Path
import re
import string
from typing import Any, ClassVar, Literal, NamedTuple

import numpy as np
import pyarrow as pa
from pydantic import BaseModel, ConfigDict, Field

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeFDataset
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
_DIGEST_BYTES = 16
"""The pair digest size in bytes, large enough that two of the 144,042 pairs never match by accident."""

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
        return _SPLITS[self]


_SPLITS = {_SourceFile.TRAIN: Split.TRAIN, _SourceFile.TEST: Split.TEST}
_QA_SOURCE_FILES = tuple(_SPLITS)


@unique
class _Stage(IntEnum):
    """The four question stages in the release."""

    UNDERSTANDING = 1
    PERCEPTION = 2
    REASONING = 3
    DECISION_MAKING = 4

    @property
    def is_closed(self) -> bool:
        """Whether the stage uses questions with fixed answer options."""
        return self in {_Stage.PERCEPTION, _Stage.REASONING}

    @property
    def is_multi_row(self) -> bool:
        """Whether the stage uses questions about 10 rows."""
        return self in {_Stage.REASONING, _Stage.DECISION_MAKING}


def _options(name: str, options: Sequence[str], *, multi_label: bool = False) -> LabelSet:
    """Build a label set named ``name`` with one label per option text, in published order.

    Returns:
        The label set. The published letter of a label is its place in it: ``a`` for the first.
    """
    labels = [Label(name=option) for option in options]
    return LabelSet(labels, multi_label=multi_label, annotations=[Annotation("name", value=name)])


def _published_letters(label_set: LabelSet) -> dict[str, str]:
    """Map each published letter of a label set to its label name, from ``a`` for the first label.

    Returns:
        The label name of each letter.
    """
    return dict(zip(string.ascii_lowercase, (label.name for label in label_set.labels), strict=False))


_COMPONENT_HEALTH = _options("component_health", ("Health", "Fault"))
_FAULT_CAUSE = _options(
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
_HEALTH_STATE = _options("health_state", ("Operating Normally", "Abnormal Degradation", "Imminent Failure"))
_ENGINE_CONDITION = _options(
    "engine_condition",
    ("Good Condition", "Moderate Condition", "Poor Condition", "Bad Condition", "Extremely Poor Condition"),
)
_FAILURE_PROBABILITY = _options("failure_probability", ("1%-10%", "10%-30%", "30%-50%", "50%-70%", "70%-100%"))


class _ClosedSpec(NamedTuple):
    stage: _Stage
    label_set: LabelSet
    stem: str
    """The question text before the ``?``."""


_REASONING_STEM = (
    "Given the time series signal <ts>, by perceiving the engine signal across 10 cycles to reflect different "
    "health states and performing temporal inference to predict the health decline trend, "
)
_ONE_CYCLE = "of the given engine signal in one cycle"


def _prints_options(options: str, label_set: LabelSet) -> bool:
    """Check whether text contains only a ``<ts>`` marker and the expected options."""
    rest = _OPTION.sub("", options).replace("<ts>", "")
    return not rest.strip() and _OPTION.findall(options) == list(_published_letters(label_set).items())


@unique
class _ClosedQuestion(StrEnum):
    """A question with a fixed stem and answer options."""

    FAN_HEALTH = "fan_health"
    LPC_HEALTH = "lpc_health"
    HPC_HEALTH = "hpc_health"
    HPT_HEALTH = "hpt_health"
    LPT_HEALTH = "lpt_health"
    FAULT_CAUSE = "fault_cause"
    HEALTH_STATE = "health_state"
    ENGINE_CONDITION = "engine_condition"
    FAILURE_PROBABILITY = "failure_probability"

    @property
    def stage(self) -> _Stage:
        """The stage of the question."""
        return _CLOSED[self].stage

    @property
    def label_set(self) -> LabelSet:
        """The label set for the question's answer options."""
        return _CLOSED[self].label_set

    @classmethod
    def of(cls, stage: _Stage, text: str) -> "_ClosedQuestion":
        """Identify a closed question from its stage, stem and options.

        Returns:
            The matching question.

        Raises:
            ValueError: If the stage, stem or options do not match a known question.
        """
        stem, _, options = text.partition("?")
        question = _BY_STEM.get(stem)
        if question is None or question.stage is not stage:
            raise ValueError(f"unknown stage {stage} closed question {text[:80]!r}")
        if not _prints_options(options, question.label_set):
            raise ValueError(f"{question} prints options other than its label set's: {options!r}")
        return question

    def parse_answer(self, answer: str) -> tuple[str, ...]:
        """Parse a published answer, such as ``a, b, e``, into the label names of its letters, in published order.

        Returns:
            The label names.

        Raises:
            ValueError: If letters are invalid, repeated, too numerous or not separated by ``", "``.
        """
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


def _health_spec(component: str) -> _ClosedSpec:
    return _ClosedSpec(_Stage.PERCEPTION, _COMPONENT_HEALTH, f"What is the health status of {component} {_ONE_CYCLE}")


_CLOSED = {
    _ClosedQuestion.FAN_HEALTH: _health_spec("fan"),
    _ClosedQuestion.LPC_HEALTH: _health_spec("LPC"),
    _ClosedQuestion.HPC_HEALTH: _health_spec("HPC"),
    _ClosedQuestion.HPT_HEALTH: _health_spec("HPT"),
    _ClosedQuestion.LPT_HEALTH: _health_spec("LPT"),
    _ClosedQuestion.FAULT_CAUSE: _ClosedSpec(
        _Stage.PERCEPTION,
        _FAULT_CAUSE,
        f"Was the timing issue in the operation {_ONE_CYCLE} caused by efficiency or flow problems",
    ),
    _ClosedQuestion.HEALTH_STATE: _ClosedSpec(
        _Stage.PERCEPTION, _HEALTH_STATE, f"What is the potential health state {_ONE_CYCLE}"
    ),
    _ClosedQuestion.ENGINE_CONDITION: _ClosedSpec(
        _Stage.REASONING, _ENGINE_CONDITION, _REASONING_STEM + "what is the qualitative condition of the engine"
    ),
    _ClosedQuestion.FAILURE_PROBABILITY: _ClosedSpec(
        _Stage.REASONING, _FAILURE_PROBABILITY, _REASONING_STEM + "what is the probability range of engine failure"
    ),
}
_BY_STEM = {spec.stem: question for question, spec in _CLOSED.items()}


class _FileCounts(NamedTuple):
    """The expected line and pair counts for a question file."""

    lines: int
    pairs: Mapping[_Stage, int]
    """The pair count for each stage, including empty answers."""
    unlabelled: Mapping[_ClosedQuestion, int]
    """The count of empty answers for each closed question with missing answers."""


class _Place(NamedTuple):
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
class _Pair:
    """A published question, its answer and its row ids."""

    place: _Place
    rows: tuple[int, ...]
    """The row ids in published order, with one or ten ids per question."""
    stage: _Stage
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
    def digest(self) -> bytes:
        """The digest of the row ids, question and answer, equal for a train pair that repeats a test pair."""
        content = json.dumps([self.rows, self.question, self.answer]).encode()
        return hashlib.blake2b(content, digest_size=_DIGEST_BYTES).digest()

    def task(self, record: Record) -> AnswerTask | ClassificationTask:
        """Build the task of a labelled pair over the Record of its rows.

        Returns:
            An answer task for an open question or a classification task for a closed question.
        """
        metadata = self.place.metadata | {_MetadataKey.STAGE: self.stage.value}
        split = self.place.source_file.task_split
        if self.closed is None:
            return AnswerTask(
                inputs=(record,), prompt=self.prompt, targets=(self.answer,), split=split, metadata=metadata
            )
        return ClassificationTask(
            inputs=(record,),
            prompt=self.prompt,
            targets=self.targets,
            label_set=self.closed.label_set,
            split=split,
            metadata=metadata | {_MetadataKey.CLOSED_QUESTION: self.closed.value},
        )


class _Turn(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)


class _QuestionTurn(_Turn):
    role: Literal["human"] = Field(alias="from")
    stage: Literal["1", "2", "3", "4"]
    attribute: Literal["open", "close"]
    value: str


class _AnswerTurn(_Turn):
    role: Literal["gpt"] = Field(alias="from")
    value: str


class _Line(DataRow):
    """A question file line with row ids, file names and alternating question and answer turns."""

    model_config = ConfigDict(extra="forbid", strict=True)

    id: str | list[str]
    name: str | list[str]
    conversations: list[_QuestionTurn | _AnswerTurn]


def _row_ids(line: _Line, n_rows: int) -> tuple[int, ...]:
    """Read row ids and check that the file names match them.

    Returns:
        One or ten row ids in published order.

    Raises:
        ValueError: If ids are invalid, repeated, out of range, the wrong count or inconsistent with names.
    """
    is_list = isinstance(line.id, list)
    ids = line.id if isinstance(line.id, list) else [line.id]
    names = line.name if isinstance(line.name, list) else [line.name]
    if isinstance(line.name, list) != is_list or names != [f"{i}.csv" for i in ids]:
        raise ValueError(f"name {line.name!r} doesn't repeat id {line.id!r}")
    if not all(_ROW_ID.fullmatch(i) for i in ids):
        raise ValueError(f"id {line.id!r} is not decimal row ids")
    rows = tuple(int(i) for i in ids)
    if is_list and len(rows) != _MULTI_ROWS:
        raise ValueError(f"a multi-row id names {len(rows)} rows, not {_MULTI_ROWS}")
    if len(set(rows)) != len(rows):
        raise ValueError(f"id {line.id!r} repeats a row")
    if max(rows) > n_rows:
        raise ValueError(f"id {line.id!r} names a row past the file's {n_rows} rows")
    return rows


def _parse_pair(place: _Place, rows: tuple[int, ...], question: object, answer: object) -> _Pair:
    """Validate a question and answer against their stage and row count.

    Returns:
        The validated pair.

    Raises:
        ValueError: If turns, stage, format, rows or answers are invalid.
    """
    if not isinstance(question, _QuestionTurn) or not isinstance(answer, _AnswerTurn):
        raise ValueError("conversations must alternate a human question and a gpt answer")
    stage = _Stage(int(question.stage))
    if (question.attribute == "close") != stage.is_closed:
        raise ValueError(f"stage {stage} questions are not {question.attribute!r}")
    if (len(rows) > 1) != stage.is_multi_row:
        raise ValueError(f"a stage {stage} question names {len(rows)} rows")
    text, reply = question.value, answer.value
    if not text.strip() or text.count("<ts>") != 1:
        raise ValueError("a question must hold one <ts> marker")
    closed = _ClosedQuestion.of(stage, text) if stage.is_closed else None
    if closed is None and not reply.strip():
        raise ValueError("an open question has an empty answer")
    # Parse here, so a malformed answer fails the read and not the task stream.
    targets = closed.parse_answer(reply) if closed is not None and reply else ()
    return _Pair(place, rows, stage, text, reply, closed, targets)


@dataclass(frozen=True)
class _QAFile:
    """A question file and the number of signal rows it can reference."""

    path: Path
    source_file: _SourceFile
    n_rows: int

    def lines(self) -> Iterator[tuple[int, list[_Pair]]]:
        """Read question file lines as lists of pairs in file order.

        Yields:
            The zero-based line number and its pairs, including empty answers.

        Raises:
            TimeFValidationError: If a line contains invalid rows, questions or answers.
        """
        for number, line in enumerate(JsonlDataReader(self.path, _Line).iter_rows()):
            try:
                yield number, self._line_pairs(number, line)
            except ValueError as exc:
                raise TimeFValidationError(f"{self.source_file.file_name} line {number + 1}: {exc}") from exc

    def _line_pairs(self, number: int, line: _Line) -> list[_Pair]:
        """Parse a line into question and answer pairs.

        Returns:
            The pairs in published order.

        Raises:
            ValueError: If the line contains invalid rows, questions or answers.
        """
        rows = _row_ids(line, self.n_rows)
        turns = line.conversations
        if not turns or len(turns) % 2:
            raise ValueError("conversations must alternate a human question and a gpt answer")
        pairs = []
        for offset in range(len(turns) // 2):
            try:
                pairs.append(
                    _parse_pair(_Place(self.source_file, number, offset), rows, *turns[2 * offset : 2 * offset + 2])
                )
            except ValueError as exc:
                raise ValueError(f"pair {offset}: {exc}") from exc
        return pairs

    def pairs(self) -> Iterator[_Pair]:
        """Yield question and answer pairs in file order."""
        for _, pairs in self.lines():
            yield from pairs


def _import_h5py() -> Any:
    """Import ``h5py`` when a file is read, so the connector loads without it.

    Returns:
        The ``h5py`` module.

    Raises:
        ImportError: If ``h5py`` is not installed.
    """
    try:
        import h5py  # ruff: ignore[import-outside-top-level]
    except ImportError as exc:
        raise ImportError("reading EngineMT-QA needs h5py, declared in this connector's requirements.txt") from exc
    return h5py


def _open_signals(path: Path) -> Any:
    """Open the signals file as a context manager for reading.

    Returns:
        The open ``h5py.File`` object.

    Raises:
        TimeFFormatError: If the file cannot be opened as HDF5.
    """
    h5py = _import_h5py()
    try:
        return h5py.File(path, "r")
    except OSError as exc:
        raise TimeFFormatError(f"{path}: cannot open the signals file: {exc}") from exc


def _check_layout(path: Path) -> int:
    """Validate the signals file's datasets, shapes, data types and row ids.

    Returns:
        The number of signal rows.

    Raises:
        TimeFValidationError: If the layout, shapes, data types or ids differ from the expected format.
        TimeFFormatError: If the file cannot be opened or read as HDF5.
    """
    h5py = _import_h5py()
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


def _read(file: Any, path: Path, row_id: int, steps: slice) -> np.ndarray:
    """Read finite signal values for selected steps of one row.

    Returns:
        The values with shape ``(steps, 33)``.

    Raises:
        TimeFFormatError: If the row is missing or its values cannot be read.
        TimeFValidationError: If a value is NaN or infinite.
    """
    try:
        values = np.asarray(file[_SEQ_DATA][row_id - 1, steps], dtype=np.float64)
    except (KeyError, IndexError, ValueError, OSError) as exc:
        raise TimeFFormatError(f"{path}: cannot read row id {row_id}: {exc}") from exc
    if not np.isfinite(values).all():
        raise TimeFValidationError(f"{path}: row id {row_id} holds a NaN or an infinite value")
    return values


def _real_steps(values: np.ndarray, where: str) -> int:
    """Count row steps before trailing zero padding.

    Returns:
        The number of steps before trailing steps with zeros in all 33 channels.

    Raises:
        TimeFValidationError: If the row is all zeros or an all-zero step precedes a nonzero step.
    """
    real = ~(values == 0).all(axis=1)
    if not real.any():
        raise TimeFValidationError(f"{where} holds only zeros")
    n_real = int(np.flatnonzero(real)[-1]) + 1
    if not real[:n_real].all():
        raise TimeFValidationError(f"{where} has a step of 33 zeros before its last real step")
    return n_real


def _row_lengths(path: Path, rows: Iterable[int]) -> dict[int, int]:
    """Find each row's length without trailing zero padding.

    Returns:
        A mapping from row ids to their number of real steps.
    """
    lengths = {}
    with _open_signals(path) as file:
        for row in sorted(rows):
            last = _read(file, path, row, slice(_N_STEPS - 1, _N_STEPS))
            if (last == 0).all():
                lengths[row] = _real_steps(_read(file, path, row, slice(None)), f"{path}: row id {row}")
            else:
                lengths[row] = _N_STEPS
    return lengths


class _RowReader:
    """Read row channels without trailing zero padding, caching the last row for its 33 signals."""

    def __init__(self, path: Path, lengths: Mapping[int, int]) -> None:
        self._path = path
        self._lengths = lengths
        self._row = lru_cache(maxsize=1)(self._read)

    def _read(self, row_id: int) -> np.ndarray:
        with _open_signals(self._path) as file:
            values = _read(file, self._path, row_id, slice(None))
        # Conversion reads only the last step of an unpadded row, so a zero step inside it fails here.
        _real_steps(values, f"{self._path}: row id {row_id}")
        return values[: self._lengths[row_id]]

    def __call__(self, row_id: int, channel: int) -> pa.Array:
        """Read one channel without trailing zero padding.

        Returns:
            The channel values as a float64 array.
        """
        return pa.array(self._row(row_id)[:, channel], type=pa.float64())


class _JoinedReader:
    """Join the first 60 steps of each of 10 rows, caching the last group for its 33 signals."""

    def __init__(self, path: Path, lengths: Mapping[int, int]) -> None:
        self._path = path
        self._lengths = lengths
        self._joined = lru_cache(maxsize=1)(self._read)

    def _read(self, rows: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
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

    def __call__(self, rows: tuple[int, ...], channel: int) -> pa.Array:
        """Read one channel from the joined rows.

        Returns:
            A float64 array of 600 values with nulls at padded steps.
        """
        values, missing = self._joined(rows)
        return pa.array(values[:, channel], mask=missing, type=pa.float64())


def _block_missing(length: int) -> np.ndarray:
    """Mark padding within the first 60 steps of a row.

    Returns:
        One flag per step, with ``True`` for padding.
    """
    return np.arange(_STEPS_PER_ROW) >= length


def _row_record(row_id: int, length: int, reader: _RowReader) -> Record:
    """Build the Record of one row: 33 lazy signals at 1 Hz.

    Returns:
        The Record, with its row id and the number of padded steps left out as metadata.
    """
    signals = tuple(
        Signal.from_loader(
            name=name,
            spec=_ROW_SPEC,
            time_axis=_ROW_AXIS,
            n_values=length,
            null_count=0,
            loader=partial(reader, row_id, channel),
        )
        for channel, name in enumerate(_CHANNELS)
    )
    metadata: dict[str, JsonValue] = {_MetadataKey.ROW_ID: row_id, _MetadataKey.PADDED_STEPS: _N_STEPS - length}
    return Record(sources=[Source(_SOURCE_NAME, signals=signals)], metadata=metadata)


def _joined_record(rows: tuple[int, ...], lengths: Mapping[int, int], reader: _JoinedReader) -> Record:
    """Build a Record by joining the first 60 steps of each of 10 rows.

    Returns:
        The Record, with the row ids and the steps taken from each row as metadata.
    """
    null_count = int(sum(_block_missing(lengths[row]).sum() for row in rows))
    signals = tuple(
        Signal.from_loader(
            name=name,
            spec=_JOINED_SPEC,
            time_axis=_JOINED_AXIS,
            n_values=_N_STEPS,
            null_count=null_count,
            loader=partial(reader, rows, channel),
        )
        for channel, name in enumerate(_CHANNELS)
    )
    metadata: dict[str, JsonValue] = {_MetadataKey.ROW_IDS: list(rows), _MetadataKey.STEPS_PER_ROW: _STEPS_PER_ROW}
    return Record(sources=[Source(_SOURCE_NAME, signals=signals)], metadata=metadata)


@dataclass
class _Scan:
    """The rows, missing labels and duplicate pairs found in question files."""

    single_rows: set[int] = field(default_factory=set)
    """The row ids referenced by labelled single-row pairs."""
    row_groups: dict[tuple[int, ...], None] = field(default_factory=dict)
    """The row groups referenced by labelled multi-row pairs, in first-seen order."""
    unlabelled: list[_Place] = field(default_factory=list)
    """The locations of closed questions with empty answers."""
    test_pairs_in_train: list[_Place] = field(default_factory=list)
    """The locations of labelled training pairs that repeat test pairs."""


def _scan(qa_files: Sequence[_QAFile], counts: Mapping[_SourceFile, _FileCounts]) -> _Scan:
    """Validate question file counts and collect rows, missing labels and duplicates.

    Returns:
        The referenced rows, unlabelled pairs and training pairs that repeat test pairs.

    Raises:
        TimeFValidationError: If a file's counts differ from the expected counts.
    """
    scan = _Scan()
    labelled: dict[_SourceFile, list[tuple[bytes, _Place]]] = {}
    for qa in qa_files:
        digests: list[tuple[bytes, _Place]] = []
        pairs: Counter[_Stage] = Counter()
        unlabelled: Counter[_ClosedQuestion] = Counter()
        n_lines = 0
        for _, line_pairs in qa.lines():
            n_lines += 1
            for pair in line_pairs:
                pairs[pair.stage] += 1
                question = pair.missing_label
                if question is not None:
                    scan.unlabelled.append(pair.place)
                    unlabelled[question] += 1
                    continue
                digests.append((pair.digest, pair.place))
                if pair.stage.is_multi_row:
                    scan.row_groups[pair.rows] = None
                else:
                    scan.single_rows.update(pair.rows)
        found = _FileCounts(n_lines, dict(pairs), dict(unlabelled))
        if found != counts[qa.source_file]:
            raise TimeFValidationError(f"{qa.path}: expected {counts[qa.source_file]}, found {found}")
        labelled[qa.source_file] = digests
    test_digests = {digest for digest, _ in labelled[_SourceFile.TEST]}
    scan.test_pairs_in_train = [place for digest, place in labelled[_SourceFile.TRAIN] if digest in test_digests]
    if scan.unlabelled:
        _LOGGER.warning("%d closed pairs have an empty answer and get no task", len(scan.unlabelled))
    if scan.test_pairs_in_train:
        _LOGGER.warning("%d train pairs repeat a test pair and get no task", len(scan.test_pairs_in_train))
    return scan


def _places_annotation(key: _AnnotationKey, places: Sequence[_Place], description: str) -> Annotation:
    pairs: list[JsonValue] = [place.metadata for place in places]
    return Annotation(key, value=len(places), description=description, metadata={"pairs": pairs})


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
                _Stage.UNDERSTANDING: 41_128,
                _Stage.PERCEPTION: 35_987,
                _Stage.REASONING: 16_300,
                _Stage.DECISION_MAKING: 8_150,
            },
            unlabelled={_ClosedQuestion.FAULT_CAUSE: 1_054, _ClosedQuestion.HEALTH_STATE: 215},
        ),
        _SourceFile.TEST: _FileCounts(
            lines=5_539,
            pairs={
                _Stage.UNDERSTANDING: 17_240,
                _Stage.PERCEPTION: 15_085,
                _Stage.REASONING: 6_768,
                _Stage.DECISION_MAKING: 3_384,
            },
            unlabelled={_ClosedQuestion.FAULT_CAUSE: 422, _ClosedQuestion.HEALTH_STATE: 78},
        ),
    }

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Convert the downloaded files into lazy Records and a stream of tasks.

        Keep the files available until the dataset is written because signal values load on demand.

        Args:
            files: The downloaded path of each source file.

        Returns:
            A dataset with the Records, the tasks, and annotations for the pairs without a task.

        Raises:
            TimeFValidationError: If file contents or counts differ from the expected release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _check_layout and _scan
        signals_path = files[_SourceFile.SIGNALS]
        n_rows = _check_layout(signals_path)
        qa_files = [_QAFile(files[source_file], source_file, n_rows) for source_file in _QA_SOURCE_FILES]
        scan = _scan(qa_files, self.SOURCE_COUNTS)
        grouped_rows = {row for rows in scan.row_groups for row in rows}
        lengths = _row_lengths(signals_path, scan.single_rows | grouped_rows)
        row_reader, joined_reader = _RowReader(signals_path, lengths), _JoinedReader(signals_path, lengths)
        records: dict[tuple[int, ...], Record] = {
            (row,): _row_record(row, lengths[row], row_reader) for row in sorted(scan.single_rows)
        }
        records |= {rows: _joined_record(rows, lengths, joined_reader) for rows in scan.row_groups}

        annotations = [
            _places_annotation(
                _AnnotationKey.UNLABELLED_PAIRS,
                scan.unlabelled,
                "How many closed pairs have an empty published answer. They are missing labels and have no task.",
            ),
            _places_annotation(
                _AnnotationKey.TEST_PAIRS_IN_TRAIN,
                scan.test_pairs_in_train,
                "How many train pairs repeat a test pair with the same rows, question and answer. They have no task.",
            ),
        ]
        dataset = TimeFDataset(metadata=self.metadata(), annotations=annotations)
        for record in records.values():
            dataset.add_record(record)

        left_out = set(scan.test_pairs_in_train)

        def tasks() -> Iterator[Task]:
            for qa in qa_files:
                for pair in qa.pairs():
                    if pair.has_label and pair.place not in left_out:
                        yield pair.task(records[pair.rows])

        dataset.set_task_stream((AnswerTask, ClassificationTask), tasks)
        return dataset


CONNECTOR = EngineMTQAConnector
