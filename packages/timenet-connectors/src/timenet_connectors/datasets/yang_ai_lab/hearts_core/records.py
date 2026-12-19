"""Records are built from HEARTS frames and audio samples."""

from collections.abc import Mapping
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any, NamedTuple

import numpy as np
import pyarrow as pa

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, RegularAxis
from timenet.errors import TimeFFormatError
from timenet.types import Annotation, TimeSeriesSpec
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, FrameTimes, frame_times_us, nested_value
from timenet_connectors.datasets.yang_ai_lab.hearts_core.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import AUDIO, Waveform
from timenet_connectors.time_axes import axis_for_offsets, offsets_from_origin


class TimedRecord(NamedTuple):
    """The source time at the start of a record is kept for alignment with its parent."""

    record: Record
    origin_us: int


def _load_values(path: Path, keys: tuple[str, ...], dtype: str) -> pa.Array:
    """Only a file path and keys are retained between reads of a frame column or waveform."""
    values = nested_value(load_payload(str(path)), keys)
    return pa.array(np.ascontiguousarray(values, dtype=np.dtype(dtype)))


@dataclass(frozen=True)
class _Frame:
    keys: tuple[str, ...]
    times: FrameTimes
    columns: Mapping[str, TimeSeriesSpec]

    def source(self, path: Path, origin_us: int) -> Source:
        """The same clock is used for every channel in a frame."""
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
    """The columns that can be read from a benchmark frame."""

    column_specs: Mapping[str, TimeSeriesSpec]
    time_columns: tuple[str, ...]
    ignored_columns: tuple[str, ...] = ()

    def read(self, keys: tuple[str, ...], frame: Any) -> _Frame:
        """A clock and its channels are selected in source order.

        Returns:
            The clock and channel specifications for one source.

        Raises:
            TimeFFormatError: If a frame has an ambiguous clock or an unknown column.
        """
        clocks = [name for name in frame.columns if name in self.time_columns]
        if len(clocks) != 1:
            raise TimeFFormatError(f"HEARTS frame {keys} needs one time column, found {clocks}")
        clock = clocks[0]
        columns = {}
        for name in frame.columns:
            if name == clock or name in self.ignored_columns:
                continue
            if name not in self.column_specs or name in columns:
                raise TimeFFormatError(f"HEARTS frame {keys} has an unknown or repeated channel {name!r}")
            columns[name] = self.column_specs[name]
        if not columns:
            raise TimeFFormatError(f"HEARTS frame {keys} has no channels")
        return _Frame(keys, frame_times_us(frame, clock), columns)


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
    """Frames are aligned to their earliest sample without changing their order.

    Returns:
        The record and its source time origin.

    Raises:
        TimeFFormatError: If the frames are absent or their clocks cannot be aligned.
    """
    record_id = case.id if name is None else f"{case.id}-{name}"
    parts = [layout.read(keys, frame) for keys, frame in frames.items()]
    if not parts:
        raise TimeFFormatError(f"HEARTS {record_id} has no frames")
    wall_clock = parts[0].times.wall_clock
    if any(part.times.wall_clock != wall_clock for part in parts):
        raise TimeFFormatError(f"HEARTS {record_id} mixes wall-clock and relative time columns")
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
    """Audio samples are read on demand at the rate specified by the release."""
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
