"""CSV files, question text, and printed series from the TSQA release.

Quotes and line breaks inside ``QA_list`` are preserved by reading its question and answer fields as text.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping, Sequence
import csv
from dataclasses import dataclass
import math
from pathlib import Path
import re
from typing import Protocol

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis, RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping, JsonValue
from timenet.types import LabelSet, MissingReason, MissingValues, Task, TimeSeriesSpec


# No unit is specified for the generic series.
SERIES = TimeSeriesSpec(spec_type="series", name="Series", unit_value=None, dtype="float64")
# An imputation question prints a gap marker in place of each missing value.
SERIES_WITH_GAPS = TimeSeriesSpec(
    spec_type="series_with_gaps",
    name="Series with gaps",
    unit_value=None,
    dtype="float64",
    missing=MissingValues(
        reason=MissingReason.REDACTED,
        description="A gap marker is printed instead of a value in the question.",
    ),
)
GAP_MARKER = "'X'"
"""The source token used for masked values in imputation questions."""


# The cell writes the two texts as they are, so the question runs up to the one separator.
_QUESTION_AND_ANSWER = re.compile(r'"question": "(?P<question>.*?)", "answer": "(?P<answer>.*)"', re.DOTALL)
_BRACKETED_LIST = re.compile(r"\[([^\[\]]*)\]")
_DECIMAL_NUMBER = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


@dataclass(frozen=True)
class PrintedSeries:
    """Numeric samples and the character offsets of their bracketed list."""

    start: int
    end: int
    """The exclusive character offset after the closing bracket."""
    values: tuple[float | None, ...]
    """Samples in printed order, with ``None`` for masked values."""

    @staticmethod
    def parse_sample(token: str) -> float:
        """One printed sample is read as a finite float64 value.

        Returns:
            The numeric value.

        Raises:
            TimeNetConnectorError: If the token is malformed or out of range.
        """
        if not _DECIMAL_NUMBER.fullmatch(token):
            raise TimeNetConnectorError(f"malformed numerical sample {token!r}")
        value = float(token)
        if not math.isfinite(value):
            raise TimeNetConnectorError(f"a printed sample is outside the finite float64 range: {token!r}")
        return value

    @property
    def has_gaps(self) -> bool:
        """Whether any value is masked in the printed list."""
        return any(value is None for value in self.values)

    def create_record(self, metadata: JsonMapping, *, time_axis: RegularAxis | OrdinalAxis) -> Record:
        """Samples are stored as float64 on the supplied time axis, with nulls where values are masked."""
        spec = SERIES_WITH_GAPS if self.has_gaps else SERIES
        signal = Signal.from_values(self.values, spec=spec, name="series", time_axis=time_axis)
        return Record(sources=[Source(name="TSQA", signals=[signal])], metadata=dict(metadata))


def find_printed_series(text: str, *, with_gaps: bool = False) -> tuple[PrintedSeries, ...]:
    """Every nonempty list in a numeric template is read as a series.

    If ``with_gaps`` is set, the imputation gap marker is accepted as a missing value.

    Returns:
        The parsed series and their character offsets.

    Raises:
        TimeNetConnectorError: If a sample is malformed or out of range.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by parse_sample
    found = []
    for match in _BRACKETED_LIST.finditer(text):
        if not match[1].strip():
            continue
        items = (item.strip() for item in match[1].split(","))
        values = tuple(None if with_gaps and item == GAP_MARKER else PrintedSeries.parse_sample(item) for item in items)
        found.append(PrintedSeries(match.start(), match.end(), values))
    return tuple(found)


def replace_printed_series_with_placeholders(text: str, series: Sequence[PrintedSeries]) -> str:
    """The supplied series are replaced by ``<series N>`` in order, starting at 1."""
    pieces = []
    cursor = 0
    for number, printed in enumerate(series, start=1):
        pieces.append(text[cursor : printed.start])
        pieces.append(f"<series {number}>")
        cursor = printed.end
    pieces.append(text[cursor:])
    return "".join(pieces)


@dataclass(frozen=True)
class ReleaseRow:
    """Question and answer text with its CSV location and source labels."""

    part: ReleaseFileSpec
    number: int
    """The row number after the header, starting at 1."""
    application_domain: str
    task_type: str
    question: str
    answer: str
    question_format: str | None = None
    """The format supplied for open-ended questions. Other parts use ``None``."""

    @property
    def time_axis(self) -> RegularAxis | OrdinalAxis:
        """The rate stated in the question is used when available."""
        rate = re.search(
            r"\b(?:sampled at|frequency of|frequency of this dataset is|sampling rate of|recorded at) (\d+) ?Hz\b",
            self.question,
        )
        return RegularAxis.from_rate_hz(int(rate[1])) if rate else OrdinalAxis()

    def malformed(self, message: str) -> TimeNetConnectorError:
        """An error is built with the source file and data row number."""
        return TimeNetConnectorError(f"{Path(self.part.filename).name} data row {self.number}: {message}")

    def task_metadata(self) -> JsonMapping:
        """The task metadata is built from the CSV location and source classification fields."""
        metadata: dict[str, JsonValue] = {
            "file": self.part.key,
            "row": self.number,
            "application_domain": self.application_domain,
            "task_type": self.task_type,
        }
        if self.question_format is not None:
            metadata["question_format"] = self.question_format
        return metadata

    def record_metadata(self, role: str) -> JsonMapping:
        """The record metadata is built from the CSV location and the record's role."""
        return {"file": self.part.key, "row": self.number, "role": role}

    def printed_series(self, text: str, *, with_gaps: bool = False) -> tuple[PrintedSeries, ...]:
        """Printed series are read with the source location included in errors.

        Returns:
            The series in text order.

        Raises:
            TimeNetConnectorError: If a sample is invalid.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        try:
            return find_printed_series(text, with_gaps=with_gaps)
        except TimeNetConnectorError as exc:
            raise self.malformed(str(exc)) from exc

    def only_printed_series_of_question(self, *, with_gaps: bool = False) -> PrintedSeries:
        """Exactly one series is expected in the question text.

        Returns:
            The parsed series.

        Raises:
            TimeNetConnectorError: If the question contains zero or multiple series.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        return self._only_printed_series("question", self.question, with_gaps=with_gaps)

    def only_printed_series_of_answer(self) -> PrintedSeries:
        """Exactly one series is expected in the answer text.

        Returns:
            The parsed series.

        Raises:
            TimeNetConnectorError: If the answer contains zero or multiple series.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        return self._only_printed_series("answer", self.answer, with_gaps=False)

    def _only_printed_series(self, text_name: str, text: str, *, with_gaps: bool) -> PrintedSeries:
        series = self.printed_series(text, with_gaps=with_gaps)
        if len(series) != 1:
            raise self.malformed(f"the {text_name} prints {len(series)} series, not one")
        return series[0]

    def question_with_series_placeholders(self, series: Sequence[PrintedSeries]) -> str:
        """The selected series are replaced in question order by numbered placeholders."""
        return replace_printed_series_with_placeholders(self.question, series)

    def match_of_answer_template(self, template: re.Pattern[str]) -> re.Match[str]:
        """The entire answer is matched against the family template.

        Returns:
            The match, including its captured fields.

        Raises:
            TimeNetConnectorError: If the answer does not match the template.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        match = template.fullmatch(self.answer)
        if match is None:
            raise self.malformed(f"answer {self.answer!r} does not follow the template {template.pattern!r}")
        return match

    def label_of_answer(self, template: re.Pattern[str], label_set: LabelSet) -> str:
        """The answer label is read from the template's ``label`` group.

        Returns:
            The label from the declared label set.

        Raises:
            TimeNetConnectorError: If the answer does not match the template or the label is outside the set.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        label = self.match_of_answer_template(template)["label"]
        if label not in label_set.names:
            raise self.malformed(f"label {label!r} is not one of {label_set.names}")
        return label


class TaskRow(Protocol):
    """A parsed question row that can be added to a TimeF dataset."""

    def add_records_and_task_to(self, dataset: TimeFDataset) -> Task:
        """The row's records and task are registered with the dataset."""
        ...


@dataclass(frozen=True)
class ReleaseFileSpec:
    """The source path, columns and row parsers for one release file."""

    key: str
    filename: str
    parsers: Mapping[str, Callable[[ReleaseRow], TaskRow]]
    columns: tuple[str, ...] = ("application_domain", "task_type", "QA_list")
    empty_rows: frozenset[int] = frozenset()

    def read_rows(self, path: Path) -> Iterator[ReleaseRow]:
        """Questions and answers are read in file order.

        Yields:
            The rows with a question and an answer.

        Raises:
            TimeNetConnectorError: If a header, row or question is invalid.
        """
        with path.open(newline="", encoding="utf-8") as stream:
            reader = csv.reader(stream, strict=True)
            number = 0
            try:
                header = tuple(next(reader, ()))
                if header != self.columns:
                    raise TimeNetConnectorError(f"{path.name}: expected columns {self.columns}, got {header}")
                for fields in reader:
                    number += 1
                    location = f"{path.name} data row {number}"
                    if len(fields) != len(header):
                        raise TimeNetConnectorError(f"{location}: expected {len(header)} columns, got {len(fields)}")
                    cells = dict(zip(header, fields, strict=True))
                    if not cells["QA_list"] and number in self.empty_rows:
                        continue
                    if not all(value.strip() for value in fields):
                        raise TimeNetConnectorError(f"{location}: empty CSV field")
                    match = _QUESTION_AND_ANSWER.fullmatch(cells["QA_list"])
                    if match is None:
                        raise TimeNetConnectorError(
                            f'{location}: QA_list does not have the form "question": ..., "answer": ...'
                        )
                    if not match["question"].strip() or not match["answer"].strip():
                        raise TimeNetConnectorError(f"{location}: empty question or answer")
                    yield ReleaseRow(
                        part=self,
                        number=number,
                        application_domain=cells["application_domain"],
                        task_type=cells["task_type"],
                        question=match["question"],
                        answer=match["answer"],
                        question_format=cells.get("question_format"),
                    )
            except csv.Error as exc:
                raise TimeNetConnectorError(f"{path.name} data row {number + 1}: {exc}") from exc

    def parse(self, row: ReleaseRow) -> TaskRow:
        """The parser is selected from the source labels for this file.

        Returns:
            The parsed task row.

        Raises:
            TimeNetConnectorError: If the label is unknown.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        label = row.question_format or row.task_type
        if label not in self.parsers:
            raise row.malformed(f"source label {label!r} is not one of {sorted(self.parsers)}")
        return self.parsers[label](row)
