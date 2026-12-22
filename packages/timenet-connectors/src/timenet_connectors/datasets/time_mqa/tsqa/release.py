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
from timenet.json import JsonMapping
from timenet.types import LabelSet, Task, TimeSeriesSpec


# No unit is specified for the generic series.
SERIES = TimeSeriesSpec(spec_type="series", name="Series", unit_value=None, dtype="float64")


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
    values: tuple[float, ...]

    def create_record(self, metadata: JsonMapping, *, time_axis: RegularAxis | OrdinalAxis) -> Record:
        """The samples are stored as one float64 signal on the supplied time axis."""
        signal = Signal.from_values(self.values, spec=SERIES, name="series", time_axis=time_axis)
        return Record(sources=[Source(name="TSQA", signals=[signal])], metadata=dict(metadata))


def find_printed_series(text: str) -> tuple[PrintedSeries, ...]:
    """Nonempty bracketed lists of numbers are read in text order.

    Returns:
        The printed series.

    Raises:
        TimeNetConnectorError: If a sample overflows float64.
    """
    found = []
    for match in _BRACKETED_LIST.finditer(text):
        items = [item.strip() for item in match[1].split(",")]
        if match[1].strip() and all(_DECIMAL_NUMBER.fullmatch(item) for item in items):
            values = tuple(float(item) for item in items)
            if any(not math.isfinite(value) for value in values):
                raise TimeNetConnectorError("a printed sample is outside the finite float64 range")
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
        return {
            "file": self.part.key,
            "row": self.number,
            "application_domain": self.application_domain,
            "task_type": self.task_type,
        }

    def record_metadata(self, role: str) -> JsonMapping:
        """The record metadata is built from the CSV location and the record's role."""
        return {"file": self.part.key, "row": self.number, "role": role}

    def printed_series(self, text: str) -> tuple[PrintedSeries, ...]:
        """Printed series are read with the source location included in errors.

        Returns:
            The series in text order.

        Raises:
            TimeNetConnectorError: If a sample is invalid.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        try:
            return find_printed_series(text)
        except TimeNetConnectorError as exc:
            raise self.malformed(str(exc)) from exc

    def only_printed_series_of_question(self) -> PrintedSeries:
        """Exactly one series is expected in the question text.

        Returns:
            The parsed series.

        Raises:
            TimeNetConnectorError: If the question contains zero or multiple series.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        series = self.printed_series(self.question)
        if len(series) != 1:
            raise self.malformed(f"the question prints {len(series)} series, not one")
        return series[0]

    def question_with_series_placeholders(self, series: Sequence[PrintedSeries]) -> str:
        """The selected series are replaced in question order by numbered placeholders."""
        return replace_printed_series_with_placeholders(self.question, series)

    def label_of_answer(self, template: re.Pattern[str], label_set: LabelSet) -> str:
        """The answer label is read from the template's ``label`` group.

        Returns:
            The label from the declared label set.

        Raises:
            TimeNetConnectorError: If the answer does not match the template or the label is outside the set.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
        match = template.fullmatch(self.answer)
        if match is None:
            raise self.malformed(f"answer {self.answer!r} does not follow the template {template.pattern!r}")
        if match["label"] not in label_set.names:
            raise self.malformed(f"label {match['label']!r} is not one of {label_set.names}")
        return match["label"]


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
        label = row.task_type
        if label not in self.parsers:
            raise row.malformed(f"task_type {label!r} is not one of {sorted(self.parsers)}")
        return self.parsers[label](row)
