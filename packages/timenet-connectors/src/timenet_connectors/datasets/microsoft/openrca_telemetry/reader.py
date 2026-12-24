"""Access to individual OpenRCA metric series and time-ordered event rows."""

from collections.abc import Iterator

import numpy as np
import pyarrow as pa

from timenet.dataset import Record
from timenet.errors import TimeFValidationError
from timenet.types import TimeInterval
from timenet.types.clock import unix_us


def iter_telemetry(
    record: Record, table: str, *, window: TimeInterval | None = None, **identifiers: str
) -> Iterator[pa.Table]:
    """Yields the rows of one telemetry table, optionally limited to a time window or metric.

    Args:
        record: A daily recording from either OpenRCA release.
        table: The relative file name, such as ``metric/metric_container.csv``.
        window: The interval on the recording's timeline. The end is excluded.
        **identifiers: Metric identifiers such as ``cmdb_id`` and ``kpi_name``.

    Yields:
        One table per matching metric series or event batch, with Unix microseconds.
        Empty windows yield no rows.

    Raises:
        TimeFValidationError: If the table, recording or requested identifiers are invalid.
    """
    if record.start_time.timestamp is None or (window is not None and window.time_series is not None):
        raise TimeFValidationError("OpenRCA requires a dated recording and a record-wide interval")
    origin = unix_us(record.start_time.timestamp)
    source = next((item for item in record.sources if item.name == table), None)
    if source is None:
        raise TimeFValidationError(f"OpenRCA recording has no table {table!r}")
    matched = False
    for group in source.sources:
        if any(group.metadata.get(key) != value for key, value in identifiers.items()):
            continue
        matched = True
        first = group.signals[0]
        if window is not None and first.span_us is not None:
            start, end = first.span_us
            if end <= window.start_us or start >= window.end_us:
                continue
        offsets = first.time_offsets_us()
        left, right = 0, len(offsets)
        if window is not None:
            left, right = map(int, np.searchsorted(offsets, [window.start_us, window.end_us]))
        if right > left:
            columns = {"unix_us": pa.array(offsets[left:right] + origin)}
            columns.update({key: pa.repeat(value, right - left) for key, value in group.metadata.items()})
            columns.update({signal.name: signal.read_steps(left, right) for signal in group.signals})
            yield pa.table(columns)
    if not matched:
        raise TimeFValidationError(f"{table} has no series matching {identifiers}")
