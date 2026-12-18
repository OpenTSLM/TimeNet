"""Convert the pinned ChatTS training JSONL release into TimeF.

Each row pairs ordered, synthetic time series with an input prompt and output
text. The ``<ts><ts/>`` markers in the prompt refer to the series in array
order. The release has no timestamps or physical units, so the signals use an
ordinal axis and an unknown value unit.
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
    """One source config's pinned JSONL file."""

    config: str
    path: Path


@dataclass(frozen=True, slots=True)
class _Row:
    """One decoded ChatTS input, output, and ordered series."""

    prompt: str
    answer: str
    series: list[list[float]]


def _parse_row(line: bytes, *, path: Path, index: int) -> _Row:
    """Decode and validate one source line with enough context to locate errors.

    Returns:
        The input text, output text, and series in source order.

    Raises:
        TimeFFormatError: If the line cannot represent one ChatTS example.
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
    """Yield row index, byte offset, and parsed row without retaining earlier rows."""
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
    """Read one row for adjacent signal loaders without holding the full release.

    Returns:
        The parsed row at the byte offset.

    Raises:
        TimeFFormatError: If the offset has no valid ChatTS row.
    """
    with path.open("rb") as handle:
        handle.seek(offset)
        line = handle.readline()
    if not line:
        raise TimeFFormatError(f"{path}: no ChatTS row at byte offset {offset}")
    # The byte offset identifies the row even when the file has no source row ids.
    return _parse_row(line, path=path, index=index)


def _values(path: Path, offset: int, row_index: int, signal_index: int) -> pa.Array:
    """Load one signal's unmodified values as float64.

    Returns:
        The source values as an Arrow array.

    Raises:
        TimeFFormatError: If the source values cannot form a non-null float64 array.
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
    """Name a source row stably across builds.

    Returns:
        The config and row index joined in one stable identifier.
    """
    return f"chatts-{config}-{index:06d}"


def _tasks(records: Sequence[Record], files: Sequence[ChatTSFile]) -> Iterator[AnswerTask]:
    """Reread source text and yield one task for each record in source order.

    Yields:
        An answer task for each source row.

    Raises:
        TimeFFormatError: If a source row no longer matches its record.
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
    """Connector for the five configs of the ChatTS training release."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build lazy ordinal records and a rereadable text-answer task stream.

        Args:
            files: The local path of the JSONL file of each config.

        Returns:
            The populated dataset.

        Raises:
            TimeFFormatError: If the file of a config is absent.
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
