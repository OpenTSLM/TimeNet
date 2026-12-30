"""Convert ChatTS training questions and synthetic time series into TimeNet answer tasks."""

from collections import Counter
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum
from functools import partial
import hashlib
import logging
from pathlib import Path
import re
import struct
from typing import Annotated, Self

import pyarrow as pa
from pydantic import Field, FiniteFloat, Strict

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset.signal_references import (
    SOURCE_MARKER,
    replace_source_markers_with_signal_references,
    signal_name_at_position,
)
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


_LOGGER = logging.getLogger(__name__)
_SPEC = TimeSeriesSpec(spec_type="chatts_series", name="Synthetic series", unit_value=None, dtype="float64")
_STATED_LENGTH = re.compile(rf"\blength\s+(?:of\s+|is\s+)?(\d+)\s*:\s*{re.escape(SOURCE_MARKER)}", re.IGNORECASE)
# Only whole numbers are matched. Decimal numbers, negative numbers and numbers with thousands
# separators are not matched.
_WHOLE_NUMBER = re.compile(r"(?<![\d.,-])\d+(?!\d|[.,]\d)")
_INTERVAL_OF_REQUESTED_MEANS = re.compile(r"mean values? for every (\d+) points", re.IGNORECASE)
_INTERVAL_OF_GIVEN_MEANS = re.compile(r"mean values? for each (\d+)-point interval", re.IGNORECASE)
_EXTREMUM_TOLERANCE = 0.005
_EXTREMUM = re.compile(
    r"\b(maximum|minimum|max|min)(?: value)?(?: observed| recorded)?"
    r"(?: (?:of|in) (?:(?!(?:minimum|maximum)\b)[a-z-]+ ){1,8}(?:is|was|reached) |"
    r" (?:of|is|was|being|at) | \(|: |, which is )"
    r"([-+]?\d+(?:\.\d+)?)(?!\d|[.,]\d|%|[eE][+-]?\d)",
    re.IGNORECASE,
)
_POINT_RANGE = re.compile(r"\b(?:between point \d+ and|from point \d+ to) point (\d+)\b", re.IGNORECASE)
_Series = Annotated[list[Annotated[FiniteFloat, Strict()]], Field(min_length=1)]


class Exclusion(Enum):
    """The reason for which a source row gets no task. The rules are applied in this order."""

    STATES_TWICE_THE_LENGTH = "states_twice_the_length"
    """A whole number in the question or in the answer is twice the length of a series, such as
    "over the 512 data points" for 256 samples."""
    ASKS_AND_ANSWERS_WITH_DIFFERENT_INTERVALS = "asks_and_answers_with_different_intervals"
    """Mean values are requested for one interval, such as every 16 points, and are given for
    another interval."""
    COMPARES_A_MODIFIED_VERSION = "compares_a_modified_version"
    """A series is compared with a "modified version" of itself. Many of these generated
    comparisons do not agree with the two series."""
    HAS_COMPETING_ANSWERS = "has_competing_answers"
    """The same question on the same ordered series has different answers. All its rows are
    excluded."""
    REPEATS_AN_EARLIER_ROW = "repeats_an_earlier_row"
    """The question, the ordered series and the answer are equal to those of an earlier row."""
    SWAPS_EXTREMA = "swaps_extrema"
    """A stated maximum matches only the minimum of the series, or vice versa."""
    EXCEEDS_SERIES_LENGTH = "exceeds_series_length"
    """A point range in the answer extends beyond every series in the question."""


class _Row(DataRow):
    input: str
    output: str
    timeseries: Annotated[list[_Series], Field(min_length=1)]

    def raise_if_text_is_blank_or_markers_do_not_match_series(self, location: str) -> None:
        if not self.input.strip() or not self.output.strip():
            raise TimeNetConnectorError(f"{location}: blank prompt or answer")
        lengths = [len(series) for series in self.timeseries]
        stated_lengths = [int(length) for length in _STATED_LENGTH.findall(self.input)]
        if self.input.count(SOURCE_MARKER) != len(lengths) or stated_lengths != lengths:
            raise TimeNetConnectorError(f"{location}: expected one marker per series with lengths {lengths}")

    def find_reason_for_exclusion(self) -> Exclusion | None:
        if self._states_twice_the_length_of_a_series():
            return Exclusion.STATES_TWICE_THE_LENGTH
        if self._asks_and_answers_with_different_intervals():
            return Exclusion.ASKS_AND_ANSWERS_WITH_DIFFERENT_INTERVALS
        if "modified version" in self.input.lower():
            return Exclusion.COMPARES_A_MODIFIED_VERSION
        return None

    def _states_twice_the_length_of_a_series(self) -> bool:
        lengths = {len(series) for series in self.timeseries}
        # A number that is also the length of another series of the row is not counted, because
        # the question states that length correctly.
        doubled_lengths = {2 * length for length in lengths} - lengths
        stated_numbers = _WHOLE_NUMBER.findall(self.input) + _WHOLE_NUMBER.findall(self.output)
        return any(int(number) in doubled_lengths for number in stated_numbers)

    def _asks_and_answers_with_different_intervals(self) -> bool:
        requested = set(_INTERVAL_OF_REQUESTED_MEANS.findall(self.input))
        given = set(_INTERVAL_OF_GIVEN_MEANS.findall(self.output))
        return bool(requested) and bool(given) and requested != given

    def recording_key(self) -> bytes:
        # Each length is included so that channel boundaries and order are preserved.
        digest = hashlib.sha256()
        for series in self.timeseries:
            digest.update(struct.pack(f"<I{len(series)}d", len(series), *series))
        return digest.digest()


@dataclass(frozen=True, slots=True)
class SourceQuestion:
    """A source question on one recording. Rows with equal values ask the same thing."""

    recording: bytes
    """The key of the ordered series."""
    prompt: str
    """The source question with its markers."""


@dataclass(frozen=True, slots=True)
class SourceAnswer:
    """The answer of the first source row that asks a question."""

    partition: str
    line: int
    """The line in the file of the partition. The first line is line 1."""
    text: str

    def find_signal_error(self, series: Sequence[pa.Array]) -> Exclusion | None:
        """Check the answer against the recording after conflicting answers have been removed."""
        if self._swaps_extrema(series):
            return Exclusion.SWAPS_EXTREMA
        longest = max(map(len, series))
        if any(int(match[1]) > longest for match in _POINT_RANGE.finditer(self.text)):
            return Exclusion.EXCEEDS_SERIES_LENGTH
        return None

    def _swaps_extrema(self, series: Sequence[pa.Array]) -> bool:
        if len(series) != 1:
            return False
        matches = _EXTREMUM.findall(self.text)
        if not matches:
            return False
        values = series[0].to_numpy()
        low, high = values.min(), values.max()
        # The generator reports extrema to two decimal places. An ambiguous match is kept.
        for label, number in matches:
            value = float(number)
            expected, opposite = (low, high) if label.lower().startswith("min") else (high, low)
            if abs(value - opposite) <= _EXTREMUM_TOLERANCE < abs(value - expected):
                return True
        return False


class ChatTSSelection:
    """The source rows that become tasks, and the number of excluded rows for each reason."""

    def __init__(self) -> None:
        self.answers: dict[SourceQuestion, SourceAnswer] = {}
        """One answer for each kept question, in source order."""
        self.recordings: dict[bytes, tuple[pa.Array, ...]] = {}
        """The ordered series of each recording that a kept question uses."""
        self.excluded_rows: Counter[Exclusion] = Counter()
        """The number of source rows that each rule excludes."""
        self._rows_of_question: Counter[SourceQuestion] = Counter()
        self._questions_with_competing_answers: set[SourceQuestion] = set()

    @classmethod
    def from_partition_files(cls, files: Mapping[str, Path]) -> Self:
        """Select the rows of the files. The files are read once, in the order of the mapping.

        Returns:
            The kept questions with their recordings, and the counts of the excluded rows.

        Raises:
            TimeNetConnectorError: If a row is malformed or its markers do not match its series.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by the reader and the row
        selection = cls()
        for partition, path in files.items():
            for line, row in enumerate(JsonlDataReader(path, _Row).iter_rows(), start=1):
                row.raise_if_text_is_blank_or_markers_do_not_match_series(f"{path}: line {line}")
                selection._keep_row_or_count_its_exclusion(row, partition, line)
        selection._filter_answers()
        return selection

    def _keep_row_or_count_its_exclusion(self, row: _Row, partition: str, line: int) -> None:
        reason = row.find_reason_for_exclusion()
        if reason is not None:
            self.excluded_rows[reason] += 1
            return
        recording = row.recording_key()
        question = SourceQuestion(recording, row.input)
        self._rows_of_question[question] += 1
        if question not in self.answers:
            self.answers[question] = SourceAnswer(partition, line, row.output)
            if recording not in self.recordings:
                self.recordings[recording] = tuple(pa.array(series, type=pa.float64()) for series in row.timeseries)
        elif self.answers[question].text != row.output:
            self._questions_with_competing_answers.add(question)

    def _filter_answers(self) -> None:
        for question, rows in self._rows_of_question.items():
            if question in self._questions_with_competing_answers:
                del self.answers[question]
                self.excluded_rows[Exclusion.HAS_COMPETING_ANSWERS] += rows
                continue
            self.excluded_rows[Exclusion.REPEATS_AN_EARLIER_ROW] += rows - 1
            reason = self.answers[question].find_signal_error(self.recordings[question.recording])
            if reason is not None:
                del self.answers[question]
                self.excluded_rows[reason] += 1
        used_recordings = {question.recording for question in self.answers}
        self.recordings = {key: series for key, series in self.recordings.items() if key in used_recordings}


def _record_of_shared_series(recording: bytes, series: Sequence[pa.Array]) -> Record:
    signals = []
    for position, values in enumerate(series):
        name = signal_name_at_position(position)
        signals.append(
            Signal(
                name=name,
                spec=_SPEC,
                time_axis=OrdinalAxis(),
                data=values,
                # The basic renderer shows the annotations of a signal, but not its name. With this
                # annotation, a reference in the question can be matched to its signal.
                annotations=[Annotation("series", value=name)],
            )
        )
    return Record(sources=[Source("ChatTS", signals=signals)], metadata={"recording_sha256": recording.hex()})


def _tasks(answers: Mapping[SourceQuestion, SourceAnswer], records: Mapping[bytes, Record]) -> Iterator[AnswerTask]:
    for question, answer in answers.items():
        record = records[question.recording]
        signal_names = [signal.name for signal in record.signals]
        yield AnswerTask(
            inputs=(record,),
            input_annotations=[item for signal in record.signals for item in signal.annotations],
            prompt=replace_source_markers_with_signal_references(question.prompt, signal_names),
            targets=answer.text,
            split=Split.TRAIN,
            metadata={"source_config": answer.partition, "source_line": answer.line},
        )


class ChatTSConnector(
    BaseHuggingFaceConnector,
    hf_repo="ChatTSRepo/ChatTS-Training-Dataset",
    source_revision="1e2ae56ae0b858d8f7b45ab935ed4346f98df83d",
    # Only the three training files used by this edition are downloaded.
    source_files={partition: f"{partition}/train.jsonl" for partition in ("align_256", "align_random", "sft")},
):
    """One recording is shared by all retained questions with the same ordered series."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Training questions are selected in one pass. The number of excluded rows is logged for each reason.

        Returns:
            The curated training set with one answer per input.

        Raises:
            TimeNetConnectorError: If the file inventory differs from the release.
        """
        if files.keys() != self.SOURCE_FILES.keys():
            raise TimeNetConnectorError(f"Unexpected ChatTS partitions: {sorted(files)}")
        selection = ChatTSSelection.from_partition_files(
            {partition: files[partition] for partition in self.SOURCE_FILES}
        )
        excluded = ", ".join(f"{reason.value}={selection.excluded_rows[reason]}" for reason in Exclusion)
        _LOGGER.warning("ChatTS: %d questions are kept. Excluded rows: %s", len(selection.answers), excluded)
        dataset = TimeFDataset(metadata=self.metadata())
        records = {
            recording: dataset.add_record(_record_of_shared_series(recording, series))
            for recording, series in selection.recordings.items()
        }
        dataset.set_task_stream([AnswerTask], partial(_tasks, selection.answers, records))
        return dataset


CONNECTOR = ChatTSConnector
