"""ChatTS questions are curated by Aionic and linked to shared synthetic recordings."""

from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from functools import lru_cache, partial
import hashlib
from pathlib import Path
import re
import struct
from typing import Annotated, ClassVar

import pyarrow as pa
from pydantic import Field, FiniteFloat, Strict, ValidationError

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow


# Only the three training files used by this edition are downloaded.
_DIGESTS = {
    "align_256": "c15d5f4c136a98916ae94a26ba522ff5009b38a0d122fa2344ed169fa41894ba",
    "align_random": "b75e4c2ade087b92c80f76539b16ea3a02af89c4f1451047a657786d02057767",
    "sft": "3f51797a4545c627d901b73828d7f9b3e64cb23b9acfe8db7e77c5568c7a5233",
}
_SPEC = TimeSeriesSpec(spec_type="chatts_series", name="Synthetic series", unit_value=None, dtype="float64")
_MARKER = "<ts><ts/>"
_LENGTH = re.compile(r"\blength\s+(?:of\s+|is\s+)?(\d+)\s*:\s*<ts><ts/>", re.IGNORECASE)
_ANSWER_LENGTH = re.compile(r"\bthe length of the time series is (\d+)\b", re.IGNORECASE)
# These generated question families are excluded even when an individual answer could be correct.
_UNRELIABLE_SFT = re.compile(
    r"\b(?:threshold|exceed\w*|below|above|less than|more than|or (?:more|less)|greater than|"
    r"higher than|lower than|at least|at most|over \d|under \d|maximum|minimum|max|min|highest|lowest|"
    r"context|vertical shift)\b",
    re.IGNORECASE,
)
_Series = Annotated[list[Annotated[FiniteFloat, Strict()]], Field(min_length=1)]


class _Row(DataRow):
    input: str
    output: str
    timeseries: Annotated[list[_Series], Field(min_length=1)]

    def check(self, location: str) -> None:
        if not self.input.strip() or not self.output.strip():
            raise TimeNetConnectorError(f"{location}: blank prompt or answer")
        lengths = [len(series) for series in self.timeseries]
        if self.input.count(_MARKER) != len(lengths) or list(map(int, _LENGTH.findall(self.input))) != lengths:
            raise TimeNetConnectorError(f"{location}: expected one marker per series with lengths {lengths}")

    def excluded(self, config: str) -> bool:
        lengths = {len(series) for series in self.timeseries}
        if any(int(length) not in lengths for length in _ANSWER_LENGTH.findall(self.output)):
            return True
        if config != "sft":
            return False
        question = self.input.rsplit(_MARKER, 1)[-1]
        return (
            "modified version" in self.input.lower()
            or _UNRELIABLE_SFT.search(question) is not None
            or _UNRELIABLE_SFT.search(self.output) is not None
        )

    def recording_key(self) -> bytes:
        # Each length is included so that channel boundaries and order are preserved.
        digest = hashlib.sha256()
        for series in self.timeseries:
            digest.update(struct.pack(f"<I{len(series)}d", len(series), *series))
        return digest.digest()


@dataclass(frozen=True, slots=True)
class _Location:
    path: Path
    line: int
    offset: int

    def parse(self, raw: bytes) -> _Row:
        where = f"{self.path}:{self.line}"
        try:
            row = _Row.model_validate_json(raw)
        except ValidationError as exc:
            raise TimeNetConnectorError(f"{where}: {exc}") from exc
        row.check(where)
        return row


@dataclass(frozen=True, slots=True)
class _Question:
    recording: bytes
    prompt: str


@dataclass(frozen=True, slots=True)
class _Example:
    config: str
    location: _Location
    lengths: tuple[int, ...]
    answer: str


def _index(files: Mapping[str, Path], digests: Mapping[str, str]) -> dict[_Question, _Example]:
    examples: dict[_Question, _Example] = {}
    conflicts: set[_Question] = set()
    for config, expected in digests.items():
        path = files[config]
        digest = hashlib.sha256()
        try:
            with path.open("rb") as stream:
                for line, raw in enumerate(stream, start=1):
                    digest.update(raw)
                    location = _Location(path, line, stream.tell() - len(raw))
                    row = location.parse(raw)
                    if row.excluded(config):
                        continue
                    key = _Question(row.recording_key(), row.input)
                    if key not in examples:
                        examples[key] = _Example(config, location, tuple(map(len, row.timeseries)), row.output)
                    elif examples[key].answer != row.output:
                        conflicts.add(key)
        except OSError as exc:
            raise TimeNetConnectorError(f"Cannot read {path}: {exc}") from exc
        if digest.hexdigest() != expected:
            raise TimeNetDownloadError(f"{path}: ChatTS checksum mismatch")
    for key in conflicts:
        del examples[key]
    return examples


def _read(location: _Location, expected: bytes) -> list[_Series]:
    try:
        with location.path.open("rb") as stream:
            stream.seek(location.offset)
            row = location.parse(stream.readline())
    except OSError as exc:
        raise TimeNetConnectorError(f"Cannot read {location.path}:{location.line}: {exc}") from exc
    if row.recording_key() != expected:
        raise TimeNetConnectorError(f"{location.path}:{location.line}: ChatTS recording changed after indexing")
    return row.timeseries


def _record(key: bytes, example: _Example, load: Callable[[], list[_Series]]) -> Record:
    signals = []
    for index, length in enumerate(example.lengths):
        name = f"s{index + 1:02d}"
        signals.append(
            Signal.from_loader(
                name=name,
                spec=_SPEC,
                time_axis=OrdinalAxis(),
                n_values=length,
                loader=lambda i=index: pa.array(load()[i], type=pa.float64()),
                annotations=[Annotation("series", value=name)],
            )
        )
    return Record(sources=[Source("ChatTS", signals=signals)], metadata={"recording_sha256": key.hex()})


def _tasks(examples: Mapping[_Question, _Example], records: Mapping[bytes, Record]) -> Iterator[AnswerTask]:
    for question, example in examples.items():
        record = records[question.recording]
        parts = question.prompt.split(_MARKER)
        prompt = parts[0] + "".join(
            f"[{signal.name}]{text}" for signal, text in zip(record.signals, parts[1:], strict=True)
        )
        yield AnswerTask(
            inputs=(record,),
            input_annotations=[item for signal in record.signals for item in signal.annotations],
            prompt=prompt,
            targets=example.answer,
            split=Split.TRAIN,
            metadata={"source_config": example.config, "source_line": example.location.line},
        )


class ChatTSConnector(
    BaseHuggingFaceConnector,
    hf_repo="ChatTSRepo/ChatTS-Training-Dataset",
    source_revision="1e2ae56ae0b858d8f7b45ab935ed4346f98df83d",
    source_files={config: f"{config}/train.jsonl" for config in _DIGESTS},
):
    """One recording is shared by all retained questions with the same ordered series."""

    DIGESTS: ClassVar[Mapping[str, str]] = _DIGESTS

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Training questions are indexed once. Samples are loaded from the pinned files on demand.

        Returns:
            The curated training set with one answer per input.

        Raises:
            TimeNetConnectorError: If the file inventory differs from the release.
        """
        if files.keys() != self.DIGESTS.keys():
            raise TimeNetConnectorError(f"Unexpected ChatTS partitions: {sorted(files)}")
        examples = _index(files, self.DIGESTS)
        dataset = TimeFDataset(metadata=self.metadata())
        records: dict[bytes, Record] = {}
        # A single parsed row is shared by adjacent channel reads within this build.
        read = lru_cache(maxsize=1)(_read)
        for question, example in examples.items():
            key = question.recording
            if key not in records:
                records[key] = dataset.add_record(_record(key, example, partial(read, example.location, key)))
        dataset.set_task_stream([AnswerTask], partial(_tasks, examples, records))
        return dataset


CONNECTOR = ChatTSConnector
