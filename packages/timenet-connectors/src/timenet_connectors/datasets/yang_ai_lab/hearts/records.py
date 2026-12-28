"""Records made from the data frames and audio samples of HEARTS cases."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any

import numpy as np
import pyarrow as pa

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.dataset.axis import IrregularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, InputModality, TimeSeriesSpec, ureg
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload
from timenet_connectors.time_axes import axis_for_offsets, offsets_from_origin


US_PER_MINUTE = 60_000_000

_AUDIO = TimeSeriesSpec(
    spec_type="audio",
    name="Audio waveform",
    unit_value=ureg.dimensionless,
    dtype="float32",
    modality=InputModality.AUDIO,
)

_MINUTES_COLUMN = "Time (min)"
_TIME_COLUMNS = ("Timestamp", "timestamp", _MINUTES_COLUMN)
# Some frames repeat their time column in minutes.
_REPEATED_TIME_COLUMN = "timestamp_min"


@dataclass(frozen=True)
class FrameRecord:
    """A record made from data frames, with the time of its first sample."""

    record: Record
    start_us: int
    """The first time in the frames, in microseconds. It places other local times on the time axis of the record."""

    def offset_us(self, local_time: Any) -> int:
        """Places a local date and time on the time axis of the record.

        Returns:
            The time in microseconds from the start of the record.
        """
        return int(np.datetime64(str(local_time), "us").astype(np.int64)) - self.start_us


def frame_record(
    case: Case,
    frames: Mapping[str, tuple[str, ...]],
    specs: Mapping[str, TimeSeriesSpec],
    *,
    subject: str,
    name: str | None = None,
) -> FrameRecord:
    """Builds a record with one source for each data frame. The frames share the time axis of the record.

    Args:
        case: The case that holds the frames.
        frames: The keys that lead to each frame in the case, by source name.
        specs: The signal type of each data column.
        subject: The ID of the subject.
        name: The name of the record in the case, for cases with more than one input record.

    Returns:
        The record and the time of its first sample.
    """
    times = {source: _frame_times(_nested_value(case.payload, keys)) for source, keys in frames.items()}
    start_us = min(int(values[0].astype(np.int64)) for values in times.values())
    sources = tuple(
        _frame_source(case, source, keys, offsets_from_origin(times[source].astype(np.int64), start_us), specs)
        for source, keys in frames.items()
    )
    record = _case_record(case, case.id if name is None else f"{case.id}-{name}", subject, sources)
    if all(values.dtype.kind == "M" for values in times.values()):
        record.annotate(
            Annotation(
                key="recording_start_local",
                value=str(np.datetime64(start_us, "us")),
                description=(
                    "The local date and time of the first sample, exactly as the source states it. "
                    "The source names no time zone."
                ),
            )
        )
    return FrameRecord(record, start_us)


def audio_record(case: Case, keys: tuple[str, ...], *, rate_hz: int, subject: str) -> Record:
    """Builds a record from an audio waveform.

    Args:
        case: The case that holds the waveform.
        keys: The keys that lead to the samples in the case.
        rate_hz: The sampling rate.
        subject: The ID of the subject.

    Returns:
        The record.
    """
    signal = Signal.from_loader(
        spec=_AUDIO,
        name="audio",
        time_axis=RegularAxis.from_rate_hz(rate_hz),
        loader=partial(_load_values, case.path, keys, _AUDIO.dtype),
        n_values=len(_nested_value(case.payload, keys)),
    )
    return _case_record(case, case.id, subject, (Source(name=".".join(keys), signals=(signal,)),))


def signal_at_offsets(
    name: str,
    spec: TimeSeriesSpec,
    axis: RegularAxis | IrregularAxis,
    offsets_us: np.ndarray,
    loader: Callable[[], pa.Array],
) -> Signal:
    """Builds a signal whose samples have the given times.

    Args:
        name: The name of the signal.
        spec: The signal type.
        axis: The time axis of ``offsets_us``. Signals with the same times share one axis.
        offsets_us: The time of each sample in microseconds from the start of the record.
        loader: Reads the values when they are needed.

    Returns:
        The signal.
    """
    return Signal.from_loader(
        spec=spec,
        name=name,
        time_axis=axis,
        loader=loader,
        time_offsets_loader=partial(pa.array, offsets_us) if isinstance(axis, IrregularAxis) else None,
        n_values=len(offsets_us),
    )


def _case_record(case: Case, record_id: str, subject: str, sources: tuple[Source, ...]) -> Record:
    record = Record(sources=sources, metadata={"source_record_id": record_id, "corpus": case.corpus})
    record.annotate(
        Annotation(
            key="subject_id",
            value=f"{case.corpus}:{subject}",
            description="The subject identifier, qualified by the HEARTS corpus directory.",
        )
    )
    return record


def _frame_source(
    case: Case, name: str, keys: tuple[str, ...], offsets_us: np.ndarray, specs: Mapping[str, TimeSeriesSpec]
) -> Source:
    columns = [
        column
        for column in _nested_value(case.payload, keys).columns
        if column not in {*_TIME_COLUMNS, _REPEATED_TIME_COLUMN}
    ]
    if unknown := [column for column in columns if column not in specs]:
        raise TimeNetConnectorError(f"{case.id} has unknown columns {unknown} in {name}")
    axis = axis_for_offsets(offsets_us)
    signals = tuple(
        signal_at_offsets(
            column,
            specs[column],
            axis,
            offsets_us,
            partial(_load_values, case.path, (*keys, column), specs[column].dtype),
        )
        for column in columns
    )
    return Source(name=name, signals=signals)


def _frame_times(frame: Any) -> np.ndarray:
    """Reads the time column of a data frame.

    Returns:
        Local dates and times as ``datetime64[us]``, or times since the start of the frame as ``timedelta64[us]``.

    Raises:
        TimeNetConnectorError: If the frame does not have exactly one time column.
    """
    columns = [column for column in frame.columns if column in _TIME_COLUMNS]
    if len(columns) != 1:
        raise TimeNetConnectorError(f"A HEARTS frame needs one time column, found {columns}")
    values = frame[columns[0]].to_numpy()
    if columns[0] == _MINUTES_COLUMN:
        return np.rint(values * US_PER_MINUTE).astype("timedelta64[us]")
    return values.astype("timedelta64[us]" if values.dtype.kind == "m" else "datetime64[us]")


def _load_values(path: Path, keys: tuple[str, ...], dtype: str) -> pa.Array:
    values = _nested_value(load_payload(str(path)), keys)
    return pa.array(np.ascontiguousarray(values, dtype=np.dtype(dtype)))


def _nested_value(payload: Any, keys: tuple[str, ...]) -> Any:
    for key in keys:
        payload = payload[key]
    return payload
