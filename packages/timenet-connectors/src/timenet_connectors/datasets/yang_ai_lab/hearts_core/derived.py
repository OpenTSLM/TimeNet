"""Source signals matched to the published HEARTS inputs."""

from collections.abc import Callable

import numpy as np
import pyarrow as pa

from timenet.connectors.context import BuildContext
from timenet.dataset import IrregularAxis, Record, RegularAxis, Signal
from timenet.errors import TimeFFormatError
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.time_axes import offsets_from_origin


def derived_signal(
    expected: Signal, original: Signal, loader: Callable[[], pa.Array], *, parent: str, atol: float = 1e-8
) -> Signal:
    """Values derived from original signals are compared with the benchmark when read.

    Returns:
        A signal with the benchmark's layout and a reference to the original signal
        in its metadata.
    """

    def checked() -> pa.Array:
        values = loader()
        reference = expected.to_arrow()
        if len(values) != len(reference) or not np.allclose(
            values.to_numpy(), reference.to_numpy(), rtol=1e-7, atol=atol, equal_nan=False
        ):
            raise TimeFFormatError(
                f"{expected.name}: values derived from {parent}/{original.id} do not reproduce the pinned HEARTS input"
            )
        return values

    return Signal.from_loader(
        spec=expected.spec,
        time_axis=expected.time_axis,
        name=expected.name,
        loader=checked,
        n_values=expected.n_values,
        time_offsets_loader=(lambda: pa.array(expected.time_offsets_us()))
        if isinstance(expected.time_axis, IrregularAxis)
        else None,
        annotations=expected.annotations,
        metadata={"parent_dataset": parent, "parent_signal": original.id},
    )


def timestamp_positions(original: Signal, timestamps: np.ndarray, *, origin_us: int) -> np.ndarray:
    """Requested timestamps are matched exactly to source samples.

    Returns:
        Sample positions in the requested order.

    Raises:
        TimeFFormatError: If a timestamp has zero or multiple source samples.
    """
    source = sample_offsets(original)
    requested = offsets_from_origin(timestamps, origin_us)
    positions = np.searchsorted(source, requested)
    if np.any(positions == source.size) or not np.array_equal(source[positions], requested):
        raise TimeFFormatError(f"{original.name}: HEARTS requests timestamps absent from the original recording")
    if np.any(np.searchsorted(source, requested, side="right") != positions + 1):
        raise TimeFFormatError(f"{original.name}: multiple source readings have the same requested timestamp")
    return positions


def sample_offsets(signal: Signal) -> np.ndarray:
    """Sample times are read from the signal or calculated from its sampling period.

    Returns:
        Times in microseconds relative to the record origin.

    Raises:
        TimeFFormatError: If the signal has no time axis.
    """
    axis = signal.time_axis
    if isinstance(axis, RegularAxis):
        if axis.period_us.denominator == 1:
            return np.arange(signal.n_values, dtype=np.int64) * axis.period_us.numerator + axis.time_offset_us(0)
        return np.fromiter(
            (axis.time_offset_us(index) for index in range(signal.n_values)), dtype=np.int64, count=signal.n_values
        )
    if isinstance(axis, IrregularAxis):
        return signal.time_offsets_us()
    raise TimeFFormatError(f"HEARTS signal {signal.name!r} has no time axis")


def parent_records(context: BuildContext, requested: set[str] | None = None) -> dict[str, Record]:
    """Records from the original release are selected by source ID.

    Returns:
        A mapping from source IDs to records.

    Raises:
        TimeFFormatError: If a source ID is missing, invalid, or repeated, or if
            a requested record is missing.
    """
    parent = context.parents[ParentAlias("original")]
    records: dict[str, Record] = {}
    for record in parent.iter_records(with_annotations=False):
        key = record.metadata.get("source_record_id")
        if not isinstance(key, str) or not key:
            raise TimeFFormatError(f"Missing source identifier on parent record {record.id}")
        if requested is not None and key not in requested:
            continue
        if key in records:
            raise TimeFFormatError(f"Repeated source identifier {key!r} in parent release")
        records[key] = record
    if requested is not None and (missing := requested.difference(records)):
        raise TimeFFormatError(f"Missing parent records: {sorted(missing)}")
    return records
