"""TimeF conversion for the ChatTS training JSONL files.

Series are linked to ``<ts><ts/>`` markers in array order. Samples are indexed by position.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any, cast

import pyarrow as pa

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeFFormatError
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector


REPO = "ChatTSRepo/ChatTS-Training-Dataset"
REVISION = "1e2ae56ae0b858d8f7b45ab935ed4346f98df83d"
CONFIGS = ("align_256", "align_random", "dev", "ift", "sft")
MARKER = "<ts><ts/>"
SPEC = TimeSeriesSpec(spec_type="chatts_series", name="ChatTS synthetic series", unit_value=None, dtype="float64")
AXIS = OrdinalAxis()


@dataclass(frozen=True, slots=True)
class ChatTSFile:
    """The pinned JSONL file for one source configuration."""

    config: str
    path: Path


@dataclass(frozen=True, slots=True)
class _Row:
    """The input text, expected output, and ordered series from one row."""

    prompt: str
    answer: str
    series: list[list[float]]


def _parse_row(line: bytes, *, path: Path, index: int) -> _Row:
    """One line is parsed as a ChatTS question with its answer and series.

    Returns:
        The validated row in source order.

    Raises:
        TimeFFormatError: If the line has invalid text, series, or prompt markers.
    """
    location = f"{path}:{index + 1}"
    try:
        raw: Any = json.loads(line)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise TimeFFormatError(f"{location}: invalid ChatTS JSON row") from exc
    if not isinstance(raw, dict):
        raise TimeFFormatError(f"{location}: expected a JSON object")
    prompt = raw.get("input")
    answer = raw.get("output")
    series = raw.get("timeseries")
    if not isinstance(prompt, str) or not isinstance(answer, str):
        raise TimeFFormatError(f"{location}: input and output must be text")
    if (
        not isinstance(series, list)
        or not series
        or any(not isinstance(values, list) or not values for values in series)
    ):
        raise TimeFFormatError(f"{location}: timeseries must be a non-empty list of non-empty lists")
    if prompt.count(MARKER) != len(series):
        raise TimeFFormatError(
            f"{location}: input has {prompt.count(MARKER)} time-series markers for {len(series)} series"
        )
    return _Row(prompt, answer, cast("list[list[float]]", series))


def _rows(source: ChatTSFile) -> Iterator[tuple[int, int, _Row]]:
    """Rows are streamed with their source indices and byte offsets."""
    with source.path.open("rb") as handle:
        index = 0
        while True:
            offset = handle.tell()
            line = handle.readline()
            if not line:
                break
            yield index, offset, _parse_row(line, path=source.path, index=index)
            index += 1


@lru_cache(maxsize=1)
def _row_at(path: Path, offset: int, index: int) -> _Row:
    """The source row is read at the byte offset saved for its signal loaders.

    Returns:
        The parsed row.

    Raises:
        TimeFFormatError: If the offset does not contain a valid row.
    """
    with path.open("rb") as handle:
        handle.seek(offset)
        line = handle.readline()
    if not line:
        raise TimeFFormatError(f"{path}: no ChatTS row at byte offset {offset}")
    # The byte offset identifies the row even when the file has no source row ids.
    return _parse_row(line, path=path, index=index)


def _values(path: Path, offset: int, row_index: int, signal_index: int) -> pa.Array:
    """A signal's samples are loaded as float64 values.

    Returns:
        The source samples in an Arrow array.

    Raises:
        TimeFFormatError: If the samples cannot be represented as non-null float64 values.
    """
    values = _row_at(path, offset, row_index).series[signal_index]
    try:
        array = pa.array(values, type=pa.float64())
    except (pa.ArrowException, TypeError, ValueError) as exc:
        raise TimeFFormatError(f"{path}:{row_index + 1}: invalid values for signal {signal_index}") from exc
    if array.null_count:
        raise TimeFFormatError(f"{path}:{row_index + 1}: null values for signal {signal_index}")
    return array


def _record_id(config: str, index: int) -> str:
    """A record ID is formed from the source configuration and row index."""
    return f"chatts-{config}-{index:06d}"


def _tasks(records: Sequence[Record], files: Sequence[ChatTSFile]) -> Iterator[AnswerTask]:
    """Source text is read again to attach answers to the stored input records.

    Yields:
        One answer task per row, in source order.

    Raises:
        TimeFFormatError: If a source row no longer matches its input record.
    """
    source_rows = ((source.config, index, row) for source in files for index, _offset, row in _rows(source))
    count = 0
    for config, index, row in source_rows:
        if count >= len(records):
            raise TimeFFormatError(f"{config} row {index}: source has more rows than the converted dataset")
        record = records[count]
        record_id = _record_id(config, index)
        if record.metadata["source_record_id"] != record_id:
            raise TimeFFormatError(f"{config} row {index}: expected record {record_id}, got {record.id}")
        yield AnswerTask(
            inputs=(record,),
            prompt=row.prompt,
            targets=(row.answer,),
            split=Split.VALIDATION if config == "dev" else Split.TRAIN,
        )
        count += 1
    if count != len(records):
        raise TimeFFormatError(f"ChatTS source has {count} rows, but the converted dataset has {len(records)} records")


class ChatTSConnector(
    BaseHuggingFaceConnector,
    hf_repo=REPO,
    source_revision=REVISION,
    source_files={config: f"{config}/train.jsonl" for config in CONFIGS},
):
    """Connector for the five published ChatTS training configurations."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Records are indexed by sample position and their values are loaded on demand.

        Args:
            files: The local JSONL file for each source configuration.

        Returns:
            The dataset with a stream of answer tasks in source order.

        Raises:
            TimeFFormatError: If a required file is missing.
        """
        missing = [config for config in CONFIGS if config not in files]
        if missing:
            raise TimeFFormatError(f"ChatTS requires the files of these configs: {', '.join(missing)}")
        sources = [ChatTSFile(config, files[config]) for config in CONFIGS]
        dataset = TimeFDataset(metadata=self.metadata())
        for source in sources:
            for index, offset, row in _rows(source):
                record_id = _record_id(source.config, index)
                signals = tuple(
                    Signal.from_loader(
                        name=f"s{signal_index:02d}",
                        spec=SPEC,
                        time_axis=AXIS,
                        n_values=len(values),
                        loader=lambda path=source.path, offset=offset, row_index=index, signal_index=signal_index: (
                            _values(path, offset, row_index, signal_index)
                        ),
                    )
                    for signal_index, values in enumerate(row.series)
                )
                dataset.add_record(
                    Record(
                        metadata={"source_record_id": record_id},
                        sources=[Source("ChatTS synthetic series", signals=signals)],
                        annotations=[Annotation("source_config", value=source.config)],
                    )
                )
        dataset.set_task_stream([AnswerTask], lambda: _tasks(dataset.records, sources))
        return dataset


CONNECTOR = ChatTSConnector
