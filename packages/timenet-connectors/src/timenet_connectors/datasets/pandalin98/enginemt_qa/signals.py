"""Read the EngineMT-QA signals file into lazy Records: one row, or the first 60 steps of 10 rows."""

from collections.abc import Callable, Iterable, Mapping
from enum import StrEnum, unique
from functools import lru_cache, partial
from pathlib import Path

import h5py
from jaxtyping import Bool, Float64
import numpy as np
import pyarrow as pa

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source
from timenet.dataset.axis import TimeAxis
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonValue
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec
from timenet_connectors.datasets.pandalin98.enginemt_qa.questions import ROWS_PER_MULTI_ROW_QUESTION, RowGroupIds


_N_STEPS = 600
_N_CHANNELS = 33
"""The number of channels in the published signals file.

The arXiv preprint says 32. The ICML version and the HDF5 file say 33.
"""
_ROW_SHAPE = (_N_STEPS, _N_CHANNELS)
_SEQ_DATA = "seq_data"
"""The HDF5 dataset name for values shaped ``(rows, steps, channels)``."""
_DATA_ID = "data_ID"
"""The HDF5 dataset name for row ids, where row ``i`` has id ``i + 1``."""
_SOURCE_NAME = "N-CMAPSS engine"
_CHANNELS = tuple(f"channel_{index:02d}" for index in range(_N_CHANNELS))
"""The release names no channel, so the names number them in source order."""

# The row Record of a single-row question.
_ROW_SPEC = TimeSeriesSpec(
    spec_type="enginemt_qa_channel",
    name="Engine signal",
    unit_value=None,
    dtype="float64",
    missing=MissingValues(
        reason=MissingReason.ALIGNMENT_PADDING,
        description="The flight ended within the row, and the release filled the rest with zeros.",
    ),
)
_ROW_AXIS = RegularAxis.from_rate_hz(1)
"""Each row holds 600 points over 10 minutes, one point per second."""

# The joined Record of a multi-row question.
_STEPS_PER_ROW = _N_STEPS // ROWS_PER_MULTI_ROW_QUESTION
"""The number of steps taken from each row for a multi-row question."""
_JOINED_SPEC = TimeSeriesSpec(
    spec_type="enginemt_qa_joined_channel",
    name="Engine signal, first 60 steps of each of 10 rows",
    unit_value=None,
    dtype="float64",
    missing=MissingValues(
        reason=MissingReason.ALIGNMENT_PADDING,
        description="The flight ended within the first 60 steps of a row, and the release filled the rest with zeros.",
    ),
)
_JOINED_AXIS = OrdinalAxis()
"""The 10 blocks are not one continuous recording, so the joined steps have an order but no clock."""


@unique
class _RecordMetadataKey(StrEnum):
    """Keys of the Record metadata."""

    ROW_ID = "row_id"
    ROW_IDS = "row_ids"
    STEPS_PER_ROW = "steps_per_row"


def _open_signals(path: Path) -> h5py.File:
    """Open the signals file as a context manager for reading."""
    try:
        return h5py.File(path, "r")
    except OSError as exc:
        raise TimeNetConnectorError(f"{path}: cannot open the signals file: {exc}") from exc


def count_validated_signal_rows(path: Path) -> int:
    """Validate the signals file's datasets, shapes, data types and row ids and return the number of signal rows."""
    with _open_signals(path) as file:
        if set(file) != {_SEQ_DATA, _DATA_ID}:
            raise TimeNetConnectorError(f"{path}: expected {_SEQ_DATA} and {_DATA_ID}, got {sorted(file)}")
        values, ids = file[_SEQ_DATA], file[_DATA_ID]
        for name, node in ((_SEQ_DATA, values), (_DATA_ID, ids)):
            if not isinstance(node, h5py.Dataset):
                raise TimeNetConnectorError(f"{path}: {name} is a {type(node).__name__}, not an HDF5 dataset")
        if values.shape is None or values.shape[1:] != _ROW_SHAPE or values.dtype != np.float64:
            raise TimeNetConnectorError(f"{path}: {_SEQ_DATA} is {values.dtype} {values.shape}")
        n_rows = values.shape[0]
        if ids.shape != (n_rows,) or not np.issubdtype(ids.dtype, np.integer):
            raise TimeNetConnectorError(f"{path}: {_DATA_ID} is {ids.dtype} {ids.shape}, not {n_rows} integer ids")
        try:
            published_ids = ids[:]
        except OSError as exc:
            raise TimeNetConnectorError(f"{path}: cannot read {_DATA_ID}: {exc}") from exc
        if not np.array_equal(published_ids, np.arange(1, n_rows + 1)):
            raise TimeNetConnectorError(f"{path}: {_DATA_ID} is not the row ids 1 to {n_rows}")
    return n_rows


def _read_row_steps(file: h5py.File, path: Path, row_id: int, steps: slice) -> Float64[np.ndarray, "steps 33"]:
    """Read the values of a slice of steps of one row."""
    try:
        values = np.asarray(file[_SEQ_DATA][row_id - 1, steps], dtype=np.float64)
    except (KeyError, IndexError, ValueError, OSError) as exc:
        raise TimeNetConnectorError(f"{path}: cannot read row id {row_id}: {exc}") from exc
    if not np.isfinite(values).all():
        raise TimeNetConnectorError(f"{path}: row id {row_id} holds a NaN or an infinite value")
    return values


def _count_real_steps(values: Float64[np.ndarray, "steps 33"], where: str) -> int:
    """Count row steps before trailing zero padding."""
    real = ~(values == 0).all(axis=1)
    if not real.any():
        raise TimeNetConnectorError(f"{where} holds only zeros")
    n_real = int(np.flatnonzero(real)[-1]) + 1
    if not real[:n_real].all():
        raise TimeNetConnectorError(f"{where} has a step of 33 zeros before its last real step")
    return n_real


def unpadded_row_lengths(path: Path, rows: Iterable[int]) -> dict[int, int]:
    """Find each row's length without trailing zero padding."""
    lengths = {}
    with _open_signals(path) as file:
        for row in sorted(rows):
            last = _read_row_steps(file, path, row, slice(_N_STEPS - 1, _N_STEPS))
            if (last == 0).all():
                lengths[row] = _count_real_steps(_read_row_steps(file, path, row, slice(None)), f"{path}: row id {row}")
            else:
                lengths[row] = _N_STEPS
    return lengths


class SignalsReader:
    """Read rows of the signals file for lazy signals, caching the last row or group for its 33 signals."""

    def __init__(self, path: Path, lengths: Mapping[int, int]) -> None:
        self._path = path
        self._lengths = lengths
        self._cached_row_values = lru_cache(maxsize=1)(self._read_row)
        self._cached_joined_values = lru_cache(maxsize=1)(self._read_joined)

    def read_row_channel(self, row_id: int, channel: int) -> pa.Array:
        """Read one channel of a row: 600 values with nulls at padded steps."""
        values, missing = self._cached_row_values(row_id)
        return pa.array(values[:, channel], mask=missing, type=pa.float64())

    def read_joined_channel(self, rows: RowGroupIds, channel: int) -> pa.Array:
        """Read one channel of the joined rows: 600 values with nulls at padded steps."""
        values, missing = self._cached_joined_values(rows)
        return pa.array(values[:, channel], mask=missing, type=pa.float64())

    def _read_row(self, row_id: int) -> tuple[Float64[np.ndarray, "600 33"], Bool[np.ndarray, " 600"]]:
        with _open_signals(self._path) as file:
            values = _read_row_steps(file, self._path, row_id, slice(None))
        # Conversion reads only the last step of an unpadded row, so a zero step inside it fails here.
        _count_real_steps(values, f"{self._path}: row id {row_id}")
        return values, np.arange(_N_STEPS) >= self._lengths[row_id]

    def _read_joined(self, rows: RowGroupIds) -> tuple[Float64[np.ndarray, "600 33"], Bool[np.ndarray, " 600"]]:
        blocks = []
        with _open_signals(self._path) as file:
            for row in rows:
                values = _read_row_steps(file, self._path, row, slice(0, _STEPS_PER_ROW))
                n_real, where = min(self._lengths[row], _STEPS_PER_ROW), f"{self._path}: row id {row}"
                # Zero steps that end the block of a longer row lie inside that row.
                if _count_real_steps(values[:n_real], where) != n_real:
                    raise TimeNetConnectorError(f"{where} has a step of 33 zeros before its last real step")
                blocks.append(values)
        lengths = np.array([self._lengths[row] for row in rows])
        missing = (np.arange(_STEPS_PER_ROW) >= lengths[:, None]).ravel()
        return np.concatenate(blocks), missing


def _build_engine_source(
    spec: TimeSeriesSpec, axis: TimeAxis, n_values: int, null_count: int, read_channel: Callable[[int], pa.Array]
) -> Source:
    """Build the engine Source: 33 lazy signals, each loaded by ``read_channel`` with its channel index."""
    signals = tuple(
        Signal.from_loader(
            name=name,
            spec=spec,
            time_axis=axis,
            n_values=n_values,
            null_count=null_count,
            loader=partial(read_channel, channel),
        )
        for channel, name in enumerate(_CHANNELS)
    )
    return Source(_SOURCE_NAME, signals=signals)


def build_row_record(row_id: int, length: int, reader: SignalsReader) -> Record:
    """Build the Record of one row: 33 lazy signals at 1 Hz."""
    source = _build_engine_source(
        _ROW_SPEC, _ROW_AXIS, _N_STEPS, _N_STEPS - length, partial(reader.read_row_channel, row_id)
    )
    return Record(sources=[source], metadata={_RecordMetadataKey.ROW_ID: row_id})


def build_joined_record(rows: RowGroupIds, lengths: Mapping[int, int], reader: SignalsReader) -> Record:
    """Build a Record by joining the first 60 steps of each of 10 rows."""
    null_count = sum(max(0, _STEPS_PER_ROW - lengths[row]) for row in rows)
    source = _build_engine_source(
        _JOINED_SPEC, _JOINED_AXIS, _N_STEPS, null_count, partial(reader.read_joined_channel, rows)
    )
    metadata: dict[str, JsonValue] = {
        _RecordMetadataKey.ROW_IDS: list(rows),
        _RecordMetadataKey.STEPS_PER_ROW: _STEPS_PER_ROW,
    }
    return Record(sources=[source], metadata=metadata)
