"""HEARTS records built from data frames and audio samples."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import Any, NamedTuple

import numpy as np
import pyarrow as pa

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, TimeSeriesSpec
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, FrameTimes, frame_times_us, nested_value
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts.release import AUDIO, Waveform
from timenet_connectors.time_axes import axis_for_offsets, offsets_from_origin


class TimedRecord(NamedTuple):
    """A record and its source time origin in microseconds, used for alignment."""

    record: Record
    origin_us: int


def _load_values(path: Path, keys: tuple[str, ...], dtype: str) -> pa.Array:
    """Signal values are loaded from the case file when requested."""
    values = nested_value(load_payload(str(path)), keys)
    return pa.array(np.ascontiguousarray(values, dtype=np.dtype(dtype)))


@dataclass(frozen=True)
class _Frame:
    keys: tuple[str, ...]
    times: FrameTimes
    columns: Mapping[str, TimeSeriesSpec]

    def source(self, path: Path, origin_us: int) -> Source:
        """The channels in a frame are placed on a shared time axis."""
        offsets = offsets_from_origin(self.times.values_us, origin_us)
        axis = axis_for_offsets(offsets)
        signals = tuple(
            Signal.from_loader(
                spec=spec,
                name=column,
                time_axis=axis,
                loader=partial(_load_values, path, (*self.keys, column), spec.dtype),
                time_offsets_loader=partial(pa.array, offsets) if isinstance(axis, IrregularAxis) else None,
                n_values=len(offsets),
            )
            for column, spec in self.columns.items()
        )
        return Source(name=".".join(self.keys), signals=signals)


@dataclass(frozen=True)
class FrameLayout:
    """The time and signal columns expected in benchmark frames."""

    column_specs: Mapping[str, TimeSeriesSpec]
    time_columns: tuple[str, ...]
    ignored_columns: tuple[str, ...] = ()
    numeric_time_units_us: Mapping[str, int] = field(default_factory=dict)
    """The number of microseconds in one unit of each numeric time column."""

    def read(self, keys: tuple[str, ...], frame: Any) -> _Frame:
        """The time column and signal columns are selected from a frame.

        Returns:
            The timestamps and signal definitions in the source column order.

        Raises:
            TimeNetConnectorError: If there is no single time column, no signal columns,
                or an unknown or repeated signal column.
        """
        clocks = [name for name in frame.columns if name in self.time_columns]
        if len(clocks) != 1:
            raise TimeNetConnectorError(f"HEARTS frame {keys} needs one time column, found {clocks}")
        clock = clocks[0]
        columns = {}
        for name in frame.columns:
            if name == clock or name in self.ignored_columns:
                continue
            if name not in self.column_specs or name in columns:
                raise TimeNetConnectorError(f"HEARTS frame {keys} has an unknown or repeated channel {name!r}")
            columns[name] = self.column_specs[name]
        if not columns:
            raise TimeNetConnectorError(f"HEARTS frame {keys} has no channels")
        times = frame_times_us(frame, clock, numeric_unit_us=self.numeric_time_units_us.get(clock))
        return _Frame(keys, times, columns)


def _record(case: Case, record_id: str, subject: str, sources: tuple[Source, ...]) -> Record:
    record = Record(sources=sources, metadata={"source_record_id": record_id, "corpus": case.corpus})
    record.annotate(
        Annotation(
            key="subject_id",
            value=f"{case.corpus}:{subject}",
            description="The subject identifier, qualified by the HEARTS corpus directory.",
        )
    )
    return record


def frame_record(
    case: Case, name: str | None, frames: Mapping[tuple[str, ...], Any], layout: FrameLayout, *, subject: str
) -> TimedRecord:
    """Frames are aligned to the earliest start time in the record.

    Returns:
        The record and its source time origin in microseconds.

    Raises:
        TimeNetConnectorError: If there are no frames or local and elapsed times are mixed.
    """
    record_id = case.id if name is None else f"{case.id}-{name}"
    parts = [layout.read(keys, frame) for keys, frame in frames.items()]
    if not parts:
        raise TimeNetConnectorError(f"HEARTS {record_id} has no frames")
    wall_clock = parts[0].times.wall_clock
    if any(part.times.wall_clock != wall_clock for part in parts):
        raise TimeNetConnectorError(f"HEARTS {record_id} mixes wall-clock and relative time columns")
    origin_us = min(int(part.times.values_us[0]) for part in parts)
    sources = tuple(part.source(case.path, origin_us) for part in parts)
    record = _record(case, record_id, subject, sources)
    if wall_clock:
        record.annotate(
            Annotation(
                key="recording_start_local",
                value=str(np.datetime64(origin_us, "us")),
                description=(
                    "The local date and time of the first sample, exactly as the source states it. "
                    "The source names no time zone."
                ),
            )
        )
    return TimedRecord(record, origin_us)


def waveform_record(case: Case, waveform: Waveform, *, subject: str) -> Record:
    """Audio is read on demand at the sampling rate specified by the release."""
    rate = waveform.rate if isinstance(waveform.rate, int) else int(case.at(waveform.rate))
    signal = Signal.from_loader(
        spec=AUDIO,
        name="audio",
        time_axis=RegularAxis.from_rate_hz(rate),
        loader=partial(_load_values, case.path, waveform.keys, AUDIO.dtype),
        n_values=len(case.at(waveform.keys)),
    )
    source = Source(name=".".join(waveform.keys), signals=(signal,))
    return _record(case, case.id, subject, (source,))
