"""Create child-owned signals while checking them against frozen benchmark inputs."""

from collections.abc import Callable

import numpy as np
import pyarrow as pa

from timenet.connectors.context import BuildContext
from timenet.dataset import IrregularAxis, Record, RegularAxis, Signal
from timenet.errors import TimeFFormatError
from timenet.types.reference_keys import ParentAlias


def derived_signal(
    expected: Signal, original: Signal, loader: Callable[[], pa.Array], *, parent: str, atol: float = 1e-8
) -> Signal:
    """Copy the benchmark signal structure with values computed from an original signal.

    Returns:
        A child-owned signal with a lazy, checked transformation and explicit provenance.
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
    """Locate exact source timestamps, rejecting absent samples instead of interpolating.

    Returns:
        Source row positions in the requested order.

    Raises:
        TimeFFormatError: If any requested timestamp is absent.
    """
    source = sample_offsets(original) + origin_us
    positions = np.searchsorted(source, timestamps)
    if np.any(positions >= len(source)) or not np.array_equal(source[positions], timestamps):
        raise TimeFFormatError(f"{original.id}: HEARTS requests timestamps absent from the original recording")
    return positions


def sample_offsets(signal: Signal) -> np.ndarray:
    """Return integer offsets for either a regular or an explicit-time signal."""
    axis = signal.time_axis
    if isinstance(axis, RegularAxis):
        if axis.period_us.denominator == 1:
            return np.arange(signal.n_values, dtype=np.int64) * axis.period_us.numerator + axis.time_offset_us(0)
        return np.fromiter(
            (axis.time_offset_us(index) for index in range(signal.n_values)), dtype=np.int64, count=signal.n_values
        )
    return signal.time_offsets_us()


def parent_records(context: BuildContext, requested: set[str] | None = None) -> dict[str, Record]:
    """Return the selected parent records keyed by the identifiers in the original release.

    Raises:
        TimeFFormatError: If an identifier is absent, repeated or invalid.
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
