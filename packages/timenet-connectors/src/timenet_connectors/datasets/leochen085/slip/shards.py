"""Readers for SLIP Parquet rows and their nested signal values."""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import pyarrow as pa
import pyarrow.parquet as pq

from timenet.dataset import Signal, TimeAxis
from timenet.types import TimeSeriesSpec


_BATCH_ROWS = 2048  # rows decoded per batch while walking a shard


@lru_cache(maxsize=1)
def nested_row_group(shard: Path, group: int, column: str) -> pa.ChunkedArray:
    """One nested column is read and cached by row group for nearby signal reads."""
    return pq.ParquetFile(shard).read_row_groups([group], columns=[column]).column(column)


@dataclass(frozen=True)
class SlipRow:
    """Scalar metadata and the location of the series for a shard row."""

    scalars: dict[str, Any]  # every column but the nested one
    lengths: list[int]  # one per series of the nested column
    shard: Path
    group: int  # the row group holding the row
    offset: int  # the row's index within that group
    column: str  # the nested column

    def signals(self, *, spec: TimeSeriesSpec, time_axis: TimeAxis) -> tuple[Signal, ...]:
        """Each series is given a signal whose values are loaded on demand.

        Returns:
            Signals named ``s00``, ``s01``, and so on in release order.
        """
        signals = []
        for index, length in enumerate(self.lengths):
            signals.append(
                Signal.from_loader(
                    name=f"s{index:02d}",
                    spec=spec,
                    time_axis=time_axis,
                    n_values=length,
                    loader=lambda index=index: (
                        nested_row_group(self.shard, self.group, self.column)[self.offset][index].values
                    ),
                )
            )
        return tuple(signals)


def iter_rows(shard: Path, column: str) -> Iterator[SlipRow]:
    """Row metadata and series lengths are read before any signal values are requested.

    Args:
        shard: The Parquet file.
        column: The nested column that holds the row's series.

    Yields:
        Shard rows in file order.
    """
    reader = pq.ParquetFile(shard)
    scalars = [name for name in reader.schema_arrow.names if name != column]
    for group in range(reader.metadata.num_row_groups):
        offset = 0
        for batch in reader.iter_batches(batch_size=_BATCH_ROWS, row_groups=[group]):
            nested = batch.column(column)
            counts = nested.value_lengths().to_pylist()
            lengths = nested.flatten().value_lengths().to_pylist()
            cursor = 0
            for row, count in zip(batch.select(scalars).to_pylist(), counts, strict=True):
                yield SlipRow(row, lengths[cursor : cursor + count], shard, group, offset, column)
                cursor += count
                offset += 1
