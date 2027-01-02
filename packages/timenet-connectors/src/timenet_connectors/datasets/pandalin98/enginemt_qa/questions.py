"""Parse the EngineMT-QA question files into question-answer pairs, and check them against the release."""

from collections import Counter
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from enum import Enum, IntEnum, StrEnum, unique
import logging
from pathlib import Path
import re
import string
from typing import Literal, NamedTuple, TypeAlias

from pydantic import BaseModel, ConfigDict, Field

from timenet.dataset import Record
from timenet.errors import TimeFValidationError, TimeNetConnectorError
from timenet.json import JsonValue
from timenet.types import Annotation, AnswerTask, ClassificationTask, LabelSet, Split
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


_LOGGER = logging.getLogger(__name__)

RowGroupIds: TypeAlias = tuple[int, ...]
"""The row ids that one question names, in published order: one for a single-row question, ten for a multi-row one."""

ROWS_PER_MULTI_ROW_QUESTION = 10
"""The number of rows in a multi-row question."""

# A published row id: a decimal number with no sign and no leading zero, such as "278".
_ROW_ID_PATTERN = re.compile(r"[1-9][0-9]*")
# One printed option of a closed question: its letter, then its text, such as "a: Health\n".
_OPTION_PATTERN = re.compile(r"([a-z]):\s+([^\n]+)\n")


@unique
class TaskMetadataKey(StrEnum):
    """Keys of the task metadata."""

    SOURCE_FILE = "source_file"
    SOURCE_LINE = "source_line"
    QA_OFFSET = "qa_offset"
    STAGE = "stage"
    CLOSED_QUESTION = "closed_question"


@unique
class SourceFile(StrEnum):
    """The signal file and the training and test question files."""

    SIGNALS = "signals"
    TRAIN = "train"
    TEST = "test"

    @property
    def file_name(self) -> str:
        """The file name in the Hugging Face repository."""
        return "time_series_data.h5" if self is SourceFile.SIGNALS else f"{self.value}_qa.jsonl"

    @property
    def task_split(self) -> Split:
        """The training or test split for the question file."""
        return Split(self.value)


QUESTION_ANSWER_SOURCE_FILES = (SourceFile.TRAIN, SourceFile.TEST)


@unique
class QuestionStage(IntEnum):
    """The four question stages in the release."""

    UNDERSTANDING = 1
    PERCEPTION = 2
    REASONING = 3
    DECISION_MAKING = 4

    @property
    def is_closed(self) -> bool:
        """Whether the stage uses questions with fixed answer options."""
        return self in {QuestionStage.PERCEPTION, QuestionStage.REASONING}

    @property
    def is_multi_row(self) -> bool:
        """Whether the stage uses questions about 10 rows."""
        return self in {QuestionStage.REASONING, QuestionStage.DECISION_MAKING}


def _build_label_set(
    name: str, options: Sequence[str], *, multi_label: bool = False, ordered: bool = False
) -> LabelSet:
    """Build a label set of the option texts in published order, so a label's letter is its place: ``a`` first."""
    return LabelSet(options, multi_label=multi_label, ordered=ordered, annotations=[Annotation("name", value=name)])


def _label_names_by_letter(label_set: LabelSet) -> dict[str, str]:
    """Map each published letter of a label set to its label name, from ``a`` for the first label."""
    return dict(zip(string.ascii_lowercase, label_set.names, strict=False))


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
_HEALTH_STATE = _build_label_set(
    "health_state", ("Operating Normally", "Abnormal Degradation", "Imminent Failure"), ordered=True
)
_ENGINE_CONDITION = _build_label_set(
    "engine_condition",
    ("Good Condition", "Moderate Condition", "Poor Condition", "Bad Condition", "Extremely Poor Condition"),
    ordered=True,
)
_FAILURE_PROBABILITY = _build_label_set(
    "failure_probability", ("1%-10%", "10%-30%", "30%-50%", "50%-70%", "70%-100%"), ordered=True
)


_REASONING_STEM = (
    "Given the time series signal <ts>, by perceiving the engine signal across 10 cycles to reflect different "
    "health states and performing temporal inference to predict the health decline trend, "
)
_ONE_CYCLE = "of the given engine signal in one cycle"


def _health_question(component: str) -> tuple[QuestionStage, LabelSet, str]:
    """Build the stage, label set and stem of the health-status question about one component."""
    return QuestionStage.PERCEPTION, _COMPONENT_HEALTH, f"What is the health status of {component} {_ONE_CYCLE}"


def _is_option_list(text_after_stem: str, label_set: LabelSet) -> bool:
    """Tell whether the text after a question's ``?`` holds only a ``<ts>`` marker and the label set's options."""
    rest = _OPTION_PATTERN.sub("", text_after_stem).replace("<ts>", "")
    return not rest.strip() and _OPTION_PATTERN.findall(text_after_stem) == list(
        _label_names_by_letter(label_set).items()
    )


@unique
class ClosedQuestion(Enum):
    """A question with a fixed stem and answer options. Its lowercase name is its ``closed_question`` metadata."""

    FAN_HEALTH = _health_question("fan")
    LPC_HEALTH = _health_question("LPC")
    HPC_HEALTH = _health_question("HPC")
    HPT_HEALTH = _health_question("HPT")
    LPT_HEALTH = _health_question("LPT")
    FAULT_CAUSE = (
        QuestionStage.PERCEPTION,
        _FAULT_CAUSE,
        f"Was the timing issue in the operation {_ONE_CYCLE} caused by efficiency or flow problems",
    )
    HEALTH_STATE = (QuestionStage.PERCEPTION, _HEALTH_STATE, f"What is the potential health state {_ONE_CYCLE}")
    ENGINE_CONDITION = (
        QuestionStage.REASONING,
        _ENGINE_CONDITION,
        _REASONING_STEM + "what is the qualitative condition of the engine",
    )
    FAILURE_PROBABILITY = (
        QuestionStage.REASONING,
        _FAILURE_PROBABILITY,
        _REASONING_STEM + "what is the probability range of engine failure",
    )

    def __init__(self, stage: QuestionStage, label_set: LabelSet, stem: str) -> None:
        self.stage = stage
        self.label_set = label_set
        self.stem = stem
        """The question text before the ``?``."""

    def __str__(self) -> str:
        return self.name.lower()

    @property
    def prompt(self) -> str:
        """The question without its options. The ``<ts>`` marker follows the ``?`` unless the stem holds it."""
        return f"{self.stem}?" if "<ts>" in self.stem else f"{self.stem}? <ts>"

    @classmethod
    def from_question_text(cls, stage: QuestionStage, text: str) -> "ClosedQuestion":
        """Identify a closed question from its stage, stem and options."""
        stem, _, text_after_stem = text.partition("?")
        question = _QUESTION_BY_STEM.get(stem)
        if question is None or question.stage is not stage:
            raise TimeNetConnectorError(f"unknown stage {stage} closed question {text[:80]!r}")
        if not _is_option_list(text_after_stem, question.label_set):
            raise TimeNetConnectorError(f"{question} prints options other than its label set's: {text_after_stem!r}")
        return question

    def parse_answer(self, answer: str) -> tuple[str, ...]:
        """Parse a published answer, such as ``a, b, e``, into the label names of its letters, in published order."""
        names_by_letter = _label_names_by_letter(self.label_set)
        letters = answer.split(", ")
        unknown = [letter for letter in letters if letter not in names_by_letter]
        if unknown:
            raise TimeNetConnectorError(f"{self}: answer {answer!r} holds letters that are not options: {unknown}")
        names = tuple(names_by_letter[letter] for letter in letters)
        try:
            self.label_set.check_targets(names)
        except TimeFValidationError as exc:
            raise TimeNetConnectorError(f"{self}: answer {answer!r}: {exc}") from exc
        return names


_QUESTION_BY_STEM = {question.stem: question for question in ClosedQuestion}

# The questions of each line in published order: the stage of an open question, or the closed question.
_SINGLE_ROW_LINE_QUESTIONS = (
    *[QuestionStage.UNDERSTANDING] * 8,
    *(question for question in ClosedQuestion if question.stage is QuestionStage.PERCEPTION),
)
_MULTI_ROW_LINE_QUESTIONS = (
    ClosedQuestion.ENGINE_CONDITION,
    ClosedQuestion.FAILURE_PROBABILITY,
    QuestionStage.DECISION_MAKING,
)


class FileCounts(NamedTuple):
    """The expected line and pair counts for a question file."""

    lines: int
    pairs: Mapping[QuestionStage, int]
    """The pair count for each stage, including empty answers."""
    unlabelled: Mapping[ClosedQuestion, int]
    """The count of empty answers for each closed question with missing answers."""


# Counted on the pinned files. They match the authors' README: 101,565 train and 42,477 test pairs.
SOURCE_COUNTS: Mapping[SourceFile, FileCounts] = {
    SourceFile.TRAIN: FileCounts(
        lines=13_291,
        pairs={
            QuestionStage.UNDERSTANDING: 41_128,
            QuestionStage.PERCEPTION: 35_987,
            QuestionStage.REASONING: 16_300,
            QuestionStage.DECISION_MAKING: 8_150,
        },
        unlabelled={ClosedQuestion.FAULT_CAUSE: 1_054, ClosedQuestion.HEALTH_STATE: 215},
    ),
    SourceFile.TEST: FileCounts(
        lines=5_539,
        pairs={
            QuestionStage.UNDERSTANDING: 17_240,
            QuestionStage.PERCEPTION: 15_085,
            QuestionStage.REASONING: 6_768,
            QuestionStage.DECISION_MAKING: 3_384,
        },
        unlabelled={ClosedQuestion.FAULT_CAUSE: 422, ClosedQuestion.HEALTH_STATE: 78},
    ),
}


class SourceLocation(NamedTuple):
    """The location of a published question and answer pair."""

    source_file: SourceFile
    line: int
    """The zero-based line number in the file."""
    offset: int
    """The zero-based pair index within the line."""

    @property
    def metadata(self) -> dict[str, JsonValue]:
        """The source file, line number and pair index, under the names that the authors' evaluation uses."""
        return {
            TaskMetadataKey.SOURCE_FILE: self.source_file.file_name,
            TaskMetadataKey.SOURCE_LINE: self.line,
            TaskMetadataKey.QA_OFFSET: self.offset,
        }


@dataclass(frozen=True)
class QuestionAnswerPair:
    """A published question, its answer and its row ids."""

    location: SourceLocation
    rows: RowGroupIds
    """The row ids in published order, with one or ten ids per question."""
    stage: QuestionStage
    question: str
    """The published question text, including its ``<ts>`` marker."""
    answer: str
    """The published answer text or option letters."""
    closed: ClosedQuestion | None
    """The closed question type, or ``None`` for an open question."""
    targets: tuple[str, ...]
    """The label names of a closed answer, in published order. Empty for an open question or an empty answer."""

    @property
    def unanswered_closed_question(self) -> ClosedQuestion | None:
        """The closed question if its published answer is empty, or ``None``. Such a pair has no task."""
        return None if self.answer else self.closed

    def build_task(self, record: Record) -> AnswerTask | ClassificationTask:
        """Build the task of a labelled pair over the Record of its rows: an answer task or a classification task."""
        metadata = self.location.metadata | {TaskMetadataKey.STAGE: self.stage.value}
        split = self.location.source_file.task_split
        if self.closed is None:
            return AnswerTask(
                inputs=(record,), prompt=self.question, targets=(self.answer,), split=split, metadata=metadata
            )
        else:
            return ClassificationTask(
                inputs=(record,),
                prompt=self.closed.prompt,
                targets=self.targets,
                label_set=self.closed.label_set,
                split=split,
                metadata=metadata | {TaskMetadataKey.CLOSED_QUESTION: str(self.closed)},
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

    model_config = ConfigDict(strict=True)

    id: str | list[str]
    name: str | list[str]
    conversations: list[_QuestionTurn | _AnswerTurn]


def _parse_row_ids(line: _QuestionFileLine, n_rows: int) -> RowGroupIds:
    """Read the one or ten row ids of a line, in published order, and check that its file names repeat them."""
    is_list = isinstance(line.id, list)
    ids = line.id if is_list else [line.id]
    names = line.name if isinstance(line.name, list) else [line.name]
    if isinstance(line.name, list) != is_list or names != [f"{i}.csv" for i in ids]:
        raise TimeNetConnectorError(f"name {line.name!r} doesn't repeat id {line.id!r}")
    if not all(_ROW_ID_PATTERN.fullmatch(i) for i in ids):
        raise TimeNetConnectorError(f"id {line.id!r} is not decimal row ids")
    row_ids = tuple(int(i) for i in ids)
    if is_list and len(row_ids) != ROWS_PER_MULTI_ROW_QUESTION:
        raise TimeNetConnectorError(f"a multi-row id names {len(row_ids)} rows, not {ROWS_PER_MULTI_ROW_QUESTION}")
    if len(set(row_ids)) != len(row_ids):
        raise TimeNetConnectorError(f"id {line.id!r} repeats a row")
    if max(row_ids) > n_rows:
        raise TimeNetConnectorError(f"id {line.id!r} names a row past the file's {n_rows} rows")
    return row_ids


def _parse_question_answer_pair(
    location: SourceLocation, row_ids: RowGroupIds, question: object, answer: object
) -> QuestionAnswerPair:
    """Validate a question and answer against their stage and row count."""
    if not isinstance(question, _QuestionTurn) or not isinstance(answer, _AnswerTurn):
        raise TimeNetConnectorError("conversations must alternate a human question and a gpt answer")
    stage = QuestionStage(int(question.stage))
    if (question.attribute == "close") != stage.is_closed:
        raise TimeNetConnectorError(f"stage {stage} questions are not {question.attribute!r}")
    if (len(row_ids) > 1) != stage.is_multi_row:
        raise TimeNetConnectorError(f"a stage {stage} question names {len(row_ids)} rows")
    text, reply = question.value, answer.value
    if text.count("<ts>") != 1:
        raise TimeNetConnectorError("a question must hold one <ts> marker")
    closed = ClosedQuestion.from_question_text(stage, text) if stage.is_closed else None
    if closed is None and not reply.strip():
        raise TimeNetConnectorError("an open question has an empty answer")
    # Parse here, so a malformed answer fails the read and not the task stream.
    targets = closed.parse_answer(reply) if closed is not None and reply else ()
    return QuestionAnswerPair(location, row_ids, stage, text, reply, closed, targets)


def _parse_line_pairs(
    line: _QuestionFileLine, source_file: SourceFile, number: int, n_rows: int
) -> list[QuestionAnswerPair]:
    """Parse a line into question and answer pairs, in published order."""
    row_ids = _parse_row_ids(line, n_rows)
    turns = line.conversations
    if not turns or len(turns) % 2:
        raise TimeNetConnectorError("conversations must alternate a human question and a gpt answer")
    pairs = []
    for offset, (question, answer) in enumerate(zip(turns[::2], turns[1::2], strict=True)):
        try:
            pairs.append(
                _parse_question_answer_pair(SourceLocation(source_file, number, offset), row_ids, question, answer)
            )
        except TimeNetConnectorError as exc:
            raise TimeNetConnectorError(f"pair {offset}: {exc}") from exc
    asked = tuple(pair.closed or pair.stage for pair in pairs)
    expected = _MULTI_ROW_LINE_QUESTIONS if len(row_ids) > 1 else _SINGLE_ROW_LINE_QUESTIONS
    if asked != expected:
        raise TimeNetConnectorError(
            f"asks {[question.name.lower() for question in asked]}, "
            f"not {[question.name.lower() for question in expected]}"
        )
    return pairs


class _LineKey(NamedTuple):
    """The row ids and the questions and answers of a line, equal for a train line that copies a test line."""

    row_ids: RowGroupIds
    questions_and_answers: tuple[tuple[str, str], ...]


def _line_key(pairs: Sequence[QuestionAnswerPair]) -> _LineKey:
    """Build the key of a line from its pairs."""
    return _LineKey(pairs[0].rows, tuple((pair.question, pair.answer) for pair in pairs))


def iter_line_pairs(path: Path, source_file: SourceFile, n_rows: int) -> Iterator[list[QuestionAnswerPair]]:
    """Yield the pairs of each line of a question file, empty answers included, in file order."""
    for number, line in enumerate(JsonlDataReader(path, _QuestionFileLine).iter_rows()):
        try:
            pairs = _parse_line_pairs(line, source_file, number, n_rows)
        except TimeNetConnectorError as exc:
            raise TimeNetConnectorError(f"{source_file.file_name} line {number + 1}: {exc}") from exc
        yield pairs


@dataclass
class QuestionAnswerSummary:
    """The rows that the labelled pairs name, and the pairs that get no task."""

    single_rows: dict[int, None] = field(default_factory=dict)
    """The row ids referenced by labelled single-row pairs, in first-seen order."""
    row_groups: dict[RowGroupIds, None] = field(default_factory=dict)
    """The row groups referenced by labelled multi-row pairs, in first-seen order."""
    unlabelled: list[SourceLocation] = field(default_factory=list)
    """The locations of closed questions with empty answers, outside the copied lines."""
    test_lines_in_train: list[int] = field(default_factory=list)
    """The zero-based numbers of the train lines that copy a test line."""


def summarize_question_answer_files(files: Mapping[str, Path], n_rows: int) -> QuestionAnswerSummary:
    """Validate question file counts and collect rows, missing labels and copied lines."""
    summary = QuestionAnswerSummary()
    test_line_keys = {_line_key(pairs) for pairs in iter_line_pairs(files[SourceFile.TEST], SourceFile.TEST, n_rows)}
    for source_file in QUESTION_ANSWER_SOURCE_FILES:
        pairs_by_stage: Counter[QuestionStage] = Counter()
        unlabelled_by_question: Counter[ClosedQuestion] = Counter()
        n_lines = 0
        for line_pairs in iter_line_pairs(files[source_file], source_file, n_rows):
            n_lines += 1
            for pair in line_pairs:
                pairs_by_stage[pair.stage] += 1
                if pair.unanswered_closed_question is not None:
                    unlabelled_by_question[pair.unanswered_closed_question] += 1
            if source_file is SourceFile.TRAIN and _line_key(line_pairs) in test_line_keys:
                summary.test_lines_in_train.append(line_pairs[0].location.line)
                continue
            for pair in line_pairs:
                if pair.unanswered_closed_question is not None:
                    summary.unlabelled.append(pair.location)
                elif pair.stage.is_multi_row:
                    summary.row_groups[pair.rows] = None
                else:
                    summary.single_rows.update(dict.fromkeys(pair.rows))
        found = FileCounts(n_lines, dict(pairs_by_stage), dict(unlabelled_by_question))
        if found != SOURCE_COUNTS[source_file]:
            raise TimeNetConnectorError(f"{files[source_file]}: expected {SOURCE_COUNTS[source_file]}, found {found}")
    if summary.unlabelled:
        _LOGGER.warning("%d closed pairs have an empty answer and get no task", len(summary.unlabelled))
    if summary.test_lines_in_train:
        _LOGGER.warning("%d train lines copy a test line and get no tasks", len(summary.test_lines_in_train))
    return summary
