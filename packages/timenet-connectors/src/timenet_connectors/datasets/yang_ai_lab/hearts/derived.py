"""Source signals matched to the published HEARTS inputs."""

from collections.abc import Callable, Mapping, Set
from dataclasses import dataclass

import numpy as np
import pyarrow as pa

from timenet.dataset import IrregularAxis, Record, RegularAxis, Signal
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.reader import TimeFReader
from timenet.types.references import DatasetRef
from timenet_connectors.time_axes import offsets_from_origin


@dataclass(frozen=True)
class ParentRecords:
    """The records of one original release that the benchmark cases were selected from."""

    release: DatasetRef
    """The original release, such as ``physionet/cgmacros@1.0.0``."""
    records_by_source_id: Mapping[str, Record]

    @classmethod
    def read_requested_from_release(
        cls, parent: TimeFReader, release: DatasetRef, requested: Set[str]
    ) -> "ParentRecords":
        """Records from the original release are selected by source ID.

        Returns:
            The requested records with the release that they were read from.

        Raises:
            TimeNetConnectorError: If a source ID is missing, invalid, or repeated, or if
                a requested record is missing.
        """
        records: dict[str, Record] = {}
        for record in parent.iter_records(with_annotations=False):
            key = record.metadata.get("source_record_id")
            if not isinstance(key, str) or not key:
                raise TimeNetConnectorError(f"Missing source identifier on record {record.id} of {release}")
            if key not in requested:
                continue
            if key in records:
                raise TimeNetConnectorError(f"Repeated source identifier {key!r} in {release}")
            records[key] = record
        if missing := requested - records.keys():
            raise TimeNetConnectorError(f"Missing records in {release}: {sorted(missing)}")
        return cls(release, records)

    def record_with_source_id(self, source_id: str) -> Record:
        """An original record is looked up by its source ID.

        Returns:
            The original record.

        Raises:
            TimeNetConnectorError: If the record was not requested from the release.
        """
        if source_id not in self.records_by_source_id:
            raise TimeNetConnectorError(f"Record {source_id!r} was not requested from {self.release}")
        return self.records_by_source_id[source_id]

    def lineage_of_copy(self, original: Record) -> JsonMapping:
        """The release and source ID of an original record are given as metadata for its copy."""
        return {"parent_dataset": str(self.release), "parent_record": original.metadata["source_record_id"]}


def benchmark_signal_checked_against_original(
    expected: Signal, original: Signal, loader: Callable[[], pa.Array], *, parent: DatasetRef, atol: float = 1e-8
) -> Signal:
    """Values derived from original signals are compared with the benchmark when read.

    The published values are stored if the derived values reproduce them.

    Returns:
        A signal with the benchmark's layout and values, and a reference to the
        original signal in its metadata.
    """

    def checked() -> pa.Array:
        values = loader()
        reference = expected.to_arrow()
        if len(values) != len(reference) or not np.allclose(
            values.to_numpy(), reference.to_numpy(), rtol=1e-7, atol=atol, equal_nan=False
        ):
            raise TimeNetConnectorError(
                f"{expected.name}: values derived from {parent}/{original.id} do not reproduce the pinned HEARTS input"
            )
        return reference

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
        metadata={"parent_dataset": str(parent), "parent_signal": original.id},
    )


def timestamp_positions(original: Signal, timestamps: np.ndarray, *, origin_us: int) -> np.ndarray:
    """Requested timestamps are matched exactly to source samples.

    Returns:
        Sample positions in the requested order.

    Raises:
        TimeNetConnectorError: If a timestamp has zero or multiple source samples.
    """
    source = sample_offsets(original)
    requested = offsets_from_origin(timestamps, origin_us)
    positions = np.searchsorted(source, requested)
    if np.any(positions == source.size) or not np.array_equal(source[positions], requested):
        raise TimeNetConnectorError(f"{original.name}: HEARTS requests timestamps absent from the original recording")
    if np.any(np.searchsorted(source, requested, side="right") != positions + 1):
        raise TimeNetConnectorError(f"{original.name}: multiple source readings have the same requested timestamp")
    return positions


def sample_offsets(signal: Signal) -> np.ndarray:
    """Sample times are read from the signal or calculated from its sampling period.

    Returns:
        Times in microseconds relative to the record origin.

    Raises:
        TimeNetConnectorError: If the signal has no time axis.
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
    raise TimeNetConnectorError(f"HEARTS signal {signal.name!r} has no time axis")
