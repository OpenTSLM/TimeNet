"""Score generated descriptions against source-addressed numeric references."""

from collections import Counter
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import re

import numpy as np

from timenet_connectors.alignment.references import AlignmentReference, AlignmentTextFormat, ReferencedValue


_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?\Z")


@dataclass(frozen=True)
class PredictedValue:
    """One parsed output clause; malformed clauses are retained as failures."""

    label: str
    text: str

    @property
    def is_valid(self) -> bool:
        """Whether this is finite numeric text or the explicit missing marker."""
        return self.text == "missing" or _NUMBER.fullmatch(self.text) is not None

    def is_exact(self, reference: ReferencedValue) -> bool:
        """Accept equivalent decimal notation without accepting approximate values."""
        if not self.is_valid:
            return False
        if reference.value == "missing" or self.text == "missing":
            return reference.value == self.text
        return Decimal(self.text) == Decimal(reference.value)

    def recovers_source_value(self, reference: ReferencedValue) -> bool:
        """Test source-dtype round-trip recovery separately from decimal equality."""
        if not self.is_valid:
            return False
        if reference.value == "missing" or self.text == "missing":
            return reference.value == self.text
        dtype = np.dtype(reference.dtype).type
        try:
            with np.errstate(over="raise", invalid="raise"):
                actual = dtype(self.text)
                expected = dtype(reference.value)
        except (ValueError, OverflowError, FloatingPointError):
            return False
        return bool(np.isfinite(actual) and actual == expected)

    def absolute_error(self, reference: ReferencedValue) -> Decimal | None:
        """Return decimal absolute error when both values are finite numbers."""
        if not self.is_valid or self.text == "missing" or reference.value == "missing":
            return None
        try:
            return abs(Decimal(self.text) - Decimal(reference.value))
        except InvalidOperation:
            return None


@dataclass(frozen=True)
class RetrievalScore:
    """Counts use every requested value, including omitted and malformed outputs."""

    requested: int
    exact: int
    recovered: int
    missing: int
    extra: int
    duplicate: int
    malformed: int
    complete: bool
    absolute_errors: tuple[Decimal, ...]


@dataclass(frozen=True)
class RetrievalPrediction:
    """Parsed generated text with strict address binding and ordering semantics."""

    values: tuple[PredictedValue, ...]

    @classmethod
    def parse(
        cls, text: str, *, text_format: AlignmentTextFormat = AlignmentTextFormat.COMPACT
    ) -> "RetrievalPrediction":
        """Parse the declared semicolon-separated output grammar without dropping errors."""
        if not text.strip():
            return cls(())
        values = []
        for clause in text.strip().split(";"):
            label, separator, value = clause.partition(text_format.separator.strip())
            values.append(
                PredictedValue(label.strip() if separator else "", value.strip() if separator else clause.strip())
            )
        return cls(tuple(values))

    def score(self, reference: AlignmentReference) -> RetrievalScore:
        """Score all required addresses and separately penalize extras and duplicates."""
        counts = Counter(value.label for value in self.values)
        unique = {value.label: value for value in self.values if counts[value.label] == 1}
        exact = 0
        recovered = 0
        missing = 0
        errors = []
        expected_labels = [answer.label for answer in reference.answers]
        for answer in reference.answers:
            prediction = unique.get(answer.label)
            if prediction is None:
                missing += 1
                continue
            exact += int(prediction.is_exact(answer))
            recovered += int(prediction.recovers_source_value(answer))
            error = prediction.absolute_error(answer)
            if error is not None:
                errors.append(error)
        extras = sum(value.label not in expected_labels for value in self.values)
        duplicates = sum(count - 1 for count in counts.values())
        malformed = sum(not value.label or not value.is_valid for value in self.values)
        correct_order = [value.label for value in self.values] == expected_labels
        return RetrievalScore(
            requested=len(reference.answers),
            exact=exact,
            recovered=recovered,
            missing=missing,
            extra=extras,
            duplicate=duplicates,
            malformed=malformed,
            complete=recovered == len(reference.answers) and correct_order and not malformed,
            absolute_errors=tuple(errors),
        )
