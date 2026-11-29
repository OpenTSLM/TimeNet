"""Typed references for generating, scoring and visualizing numerical descriptions."""

from decimal import Decimal, InvalidOperation
from enum import Enum
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from timenet.dataset import Record
from timenet.errors import TimeFValidationError
from timenet.types import AnswerTask, Split


class AlignmentFamily(Enum):
    """The independently reported learning problems in the alignment corpus."""

    SCALAR = "scalar"
    FORWARD = "forward"
    REORDERED = "reordered"
    SELECTED = "selected"
    CHANNELS = "channels"
    FACTS = "facts"
    M4 = "m4"


class SourcePosition(BaseModel):
    """One zero-based observed position, preserving its channel identity."""

    model_config = ConfigDict(extra="forbid", frozen=True)
    channel: Annotated[str, Field(min_length=1, pattern=r"^[A-Za-z][A-Za-z0-9_]*$")]
    index: Annotated[int, Field(strict=True, ge=0)]

    def label(self) -> str:
        """Return an unambiguous address suitable for a question or description."""
        return f"{self.channel}[{self.index}]"


class ReferencedValue(BaseModel):
    """A numeric answer and the input positions that support it.

    Missingness is represented by the literal ``missing``, never a numeric placeholder.
    Arithmetic facts may have multiple supporting positions.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)
    label: Annotated[str, Field(min_length=1, pattern=r"^[^;=\n]+$")]
    value: str
    sources: Annotated[tuple[SourcePosition, ...], Field(min_length=1)]
    dtype: Literal["float32", "float64"] = "float64"

    @field_validator("value")
    @classmethod
    def finite_number_or_missing(cls, value: str) -> str:
        """Require an explicit missing marker or a finite decimal number.

        Returns:
            The validated target text.

        Raises:
            TimeFValidationError: If the target is not finite numeric text or ``missing``.
        """
        if value == "missing":
            return value
        try:
            finite = Decimal(value).is_finite()
        except InvalidOperation as error:
            raise TimeFValidationError(f"Invalid alignment value: {value!r}") from error
        if not finite:
            raise TimeFValidationError(f"Nonfinite alignment value: {value!r}")
        return value

    def description(self) -> str:
        """Render one factual clause with an explicitly addressed value."""
        return f"{self.label} = {self.value}"


class TargetSpan(BaseModel):
    """The half-open character interval of a value in the target description."""

    model_config = ConfigDict(extra="forbid", frozen=True)
    answer_index: Annotated[int, Field(ge=0)]
    start: Annotated[int, Field(ge=0)]
    end: Annotated[int, Field(gt=0)]


class AlignmentReference(BaseModel):
    """The versioned task metadata used by generation, evaluation and attention replay."""

    model_config = ConfigDict(extra="forbid", frozen=True)
    schema_version: Literal[1] = 1
    family: AlignmentFamily
    group_id: Annotated[str, Field(min_length=1)]
    difficulty: Literal["standard", "long", "many_channels", "numeric_range"] = "standard"
    variant: Literal["original", "requested_edit", "irrelevant_edit"] = "original"
    answers: Annotated[tuple[ReferencedValue, ...], Field(min_length=1)]

    @model_validator(mode="after")
    def unique_labels(self) -> Self:
        """Reject repeated answer addresses whose evaluation would be ambiguous.

        Returns:
            This reference after validation.

        Raises:
            TimeFValidationError: If an answer label occurs more than once.
        """
        labels = [answer.label for answer in self.answers]
        if len(set(labels)) != len(labels):
            raise TimeFValidationError("Alignment answer labels must be unique")
        return self

    def description(self) -> str:
        """Render all requested values in the declared order."""
        return "; ".join(answer.description() for answer in self.answers)

    def target_spans(self) -> tuple[TargetSpan, ...]:
        """Locate numeric spans without searching for potentially repeated values."""
        spans = []
        offset = 0
        for index, answer in enumerate(self.answers):
            start = offset + len(answer.label) + 3
            end = start + len(answer.value)
            spans.append(TargetSpan(answer_index=index, start=start, end=end))
            offset = end + 2
        return tuple(spans)

    def context(self, *, question: bool) -> str:
        """Declare requested addresses and output syntax without exposing target values."""
        labels = "; ".join(answer.label for answer in self.answers)
        instruction = "What are the values of" if question else "Description addresses:"
        return (
            f"{instruction} {labels}\n"
            "Indices start at zero. Output each address followed by ' = ' and its value, "
            "in the listed order, separated by '; '. Use 'missing' for an unobserved value. "
            "For difference(a,b), give a minus b; for greater(a,b), give 1 if a > b, else 0. "
            "For min_at or max_at, list all tied indices in increasing order using numbered labels."
        )

    def create_task(self, record: Record, *, split: Split) -> AnswerTask:
        """Attach the reference to a native task; held-out tasks use retrieval questions.

        Returns:
            A task whose metadata is excluded from its model-facing prompt.
        """
        return AnswerTask(
            inputs=[record],
            prompt=self.context(question=split is not Split.TRAIN),
            targets=self.description(),
            split=split,
            metadata={"alignment": self.model_dump(mode="json")},
        )
