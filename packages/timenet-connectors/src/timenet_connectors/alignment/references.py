"""Typed references for generating, scoring and visualizing numerical descriptions."""

from decimal import Decimal, InvalidOperation
from enum import Enum
import re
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


class AlignmentTextFormat(Enum):
    """Explicit output grammars; compact releases remain reproducible."""

    COMPACT = "compact"
    READABLE = "readable"
    INDEXED = "indexed"

    @property
    def separator(self) -> str:
        """The delimiter between an address and its numeric value."""
        return " is: " if self is AlignmentTextFormat.READABLE else " = "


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

    def description(self, text_format: AlignmentTextFormat = AlignmentTextFormat.COMPACT) -> str:
        """Render one factual clause with an explicitly addressed value."""
        return f"{self.label}{text_format.separator}{self.value}"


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
    text_format: AlignmentTextFormat = Field(
        default=AlignmentTextFormat.COMPACT, exclude_if=lambda value: value is AlignmentTextFormat.COMPACT
    )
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
        return "; ".join(answer.description(self.text_format) for answer in self.answers)

    def as_readable(self, record: Record) -> "AlignmentReference":
        """Return the verbose channel-address view, preserving source positions.

        Returns:
            The derived reference with verbose addresses.
        """
        return self.as_text_format(record, AlignmentTextFormat.READABLE)

    def as_text_format(self, record: Record, text_format: AlignmentTextFormat) -> "AlignmentReference":
        """Render addresses using the input's channel order, preserving reference values.

        Returns:
            A derived text view with unchanged source positions, values and split identity.

        Raises:
            TimeFValidationError: If channel names cannot be bound unambiguously.
        """
        if self.text_format is text_format:
            return self
        if self.text_format is not AlignmentTextFormat.COMPACT or text_format is AlignmentTextFormat.COMPACT:
            raise TimeFValidationError("Derive channel-address views from the original compact reference")
        channels = tuple(signal.name for signal in record.walk_signals())
        if len(set(channels)) != len(channels):
            raise TimeFValidationError("Readable alignment requires unique channel names")
        if self.family in {AlignmentFamily.FORWARD, AlignmentFamily.REORDERED} and len(channels) != 1:
            raise TimeFValidationError("Full-sequence alignment requires exactly one input channel")
        labels = {}
        for answer in self.answers:
            for source in answer.sources:
                if source.channel not in channels:
                    raise TimeFValidationError(f"Unknown alignment channel: {source.channel}")
                number = channels.index(source.channel)
                if text_format is AlignmentTextFormat.READABLE:
                    labels[source.label()] = f"Time series channel {number}, value {source.index}"
                    labels[source.channel] = f"Time series channel {number}"
                else:
                    labels[source.label()] = f"Channel{number}[{source.index}]"
                    labels[source.channel] = f"Channel{number}"
        # Match complete addresses before channel names; do not replace a substring
        # inside another channel name or rewrite text inserted by this substitution.
        rendered = dict(labels)
        facts = [answer.label for answer in self.answers if answer.label not in labels]
        if facts:
            pattern = re.compile(
                r"(?<![A-Za-z0-9_])(?:"
                + "|".join(re.escape(label) for label in sorted(labels, key=len, reverse=True))
                + r")(?![A-Za-z0-9_])"
            )
            rendered.update({label: pattern.sub(lambda match: labels[match.group()], label) for label in facts})
        answers = tuple(answer.model_copy(update={"label": rendered[answer.label]}) for answer in self.answers)
        return self.model_copy(update={"text_format": text_format, "answers": answers})

    def target_spans(self) -> tuple[TargetSpan, ...]:
        """Locate numeric spans without searching for potentially repeated values."""
        spans = []
        offset = 0
        for index, answer in enumerate(self.answers):
            start = offset + len(answer.label) + len(self.text_format.separator)
            end = start + len(answer.value)
            spans.append(TargetSpan(answer_index=index, start=start, end=end))
            offset = end + 2
        return tuple(spans)

    def context(self, *, question: bool) -> str:
        """Declare requested addresses and output syntax without exposing target values."""
        labels = "; ".join(answer.label for answer in self.answers)
        readable_syntax = ""
        if self.text_format is AlignmentTextFormat.READABLE:
            readable_syntax = "Write each value address as 'Time series channel N, value I'. "
            if self.family in {AlignmentFamily.FORWARD, AlignmentFamily.REORDERED}:
                # These single-channel tasks can request 1,000 values. Declare the
                # channel once so the prompt leaves room for every readable answer.
                indices = ", ".join(str(answer.sources[0].index) for answer in self.answers)
                labels = f"Time series channel 0, value indices in this exact order: {indices}"
        elif self.text_format is AlignmentTextFormat.INDEXED:
            readable_syntax = "Write each value address as 'ChannelN[I]'. "
            if self.family in {AlignmentFamily.FORWARD, AlignmentFamily.REORDERED}:
                indices = ", ".join(str(answer.sources[0].index) for answer in self.answers)
                labels = f"Channel0 indices in this exact order: {indices}"
        instruction = "What are the values of" if question else "Description addresses:"
        return (
            f"{instruction} {labels}\n"
            f"{readable_syntax}"
            f"Indices start at zero. Output each address followed by '{self.text_format.separator}' and its value, "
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
