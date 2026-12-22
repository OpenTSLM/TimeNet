"""Glucose windows and meal photographs selected for the HEARTS cases."""

from dataclasses import dataclass

import numpy as np

from timenet.dataset import Source
from timenet.errors import TimeNetConnectorError
from timenet.types import ForecastingTask, TimeInterval
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, frame_times_us, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.release import (
    COLUMN_SPECS,
    HELD_OUT_READINGS,
    PHOTOGRAPHS,
    PHOTOGRAPHS_SOURCE,
    GlucoseTaskDef,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import FrameLayout, TimedRecord, frame_record
from timenet_connectors.datasets.yang_ai_lab.hearts.release import REPO, REVISION, US_PER_MINUTE
from timenet_connectors.sources.images import image_signal


_LAYOUT = FrameLayout(
    COLUMN_SPECS, ("Timestamp", "Time (min)"), ("timestamp_min",), numeric_time_units_us={"Time (min)": US_PER_MINUTE}
)


@dataclass(frozen=True)
class GlucoseMask:
    """The positions and timestamps of the glucose readings to be hidden."""

    rows: np.ndarray
    offsets_us: np.ndarray

    @classmethod
    def from_case(cls, case: Case[GlucoseTaskDef], origin_us: int) -> "GlucoseMask":
        """The mask bounds and row labels are checked against the input timestamps.

        Returns:
            The positions and times of the 30 rows, including both bounds.

        Raises:
            TimeNetConnectorError: If the bounds or row labels do not match the 30 selected readings.
        """
        payload = case.payload
        frame = payload["window_df"]
        times = frame_times_us(frame, "Timestamp").values_us
        start = local_timestamp_us(payload["mask_start"])
        end = local_timestamp_us(payload["mask_end"])
        positions = np.flatnonzero((times >= start) & (times <= end))
        if (
            len(positions) != HELD_OUT_READINGS
            or times[positions[0]] != start
            or times[positions[-1]] != end
            or not frame.index.is_unique
            or not np.array_equal(frame.index.take(positions), payload["mask_indices"])
        ):
            raise TimeNetConnectorError(
                f"HEARTS {case.id} mask_indices must identify all {HELD_OUT_READINGS} rows in the mask interval in order"
            )
        return cls(positions, times[positions] - origin_us)


def case_records(case: Case[GlucoseTaskDef]) -> tuple[TimedRecord, ...]:
    """Comparison windows are kept in separate records. Forecast frames share a time axis.

    Returns:
        The input records and their local time origins in microseconds.
    """
    frames = case.definition.frames
    if case.definition.separate_subjects:
        return tuple(_window(case, (frame,), name=frame) for frame in frames)
    built = _window(case, frames)
    if case.definition.task_type is ForecastingTask:
        record, origin_us = built
        meal_us = local_timestamp_us(case.payload["meal_time"]) - origin_us
        record.time_span = TimeInterval.micros(0, meal_us + HELD_OUT_READINGS * US_PER_MINUTE)
    return (built,)


def original_record_ids_of_case(case: Case[GlucoseTaskDef]) -> tuple[str, ...]:
    """The source IDs of the original recordings of the subjects in a case are returned."""
    if case.definition.separate_subjects:
        return tuple(_original_record_id(case.subject(_subject_key(frame))) for frame in case.definition.frames)
    return (_original_record_id(case.subject(_subject_key(None))),)


def photographs_source(case: Case[GlucoseTaskDef]) -> Source:
    """The four meal photographs are stored as image signals in one source."""
    mapping = case.payload[PHOTOGRAPHS_SOURCE]
    signals = tuple(image_signal(mapping[name], name=name) for name in PHOTOGRAPHS)
    # These are separately published benchmark assets, not copies of a parent signal.
    metadata = {"source": f"{REPO}@{REVISION}/{case.directory}/{case.path.name}"}
    return Source(name=PHOTOGRAPHS_SOURCE, signals=signals, metadata=metadata)


def _subject_key(window: str | None) -> str:
    return "subject_id" if window is None else f"{window}_subject"


def _original_record_id(subject: str) -> str:
    return f"cgmacros-{subject}"


def _window(case: Case[GlucoseTaskDef], keys: tuple[str, ...], *, name: str | None = None) -> TimedRecord:
    subject = case.subject(_subject_key(name))
    frames: dict[tuple[str, ...], object] = {(key,): case.payload[key] for key in keys}
    built = frame_record(case, name, frames, _LAYOUT, subject=subject)
    built.record.metadata["parent_record"] = _original_record_id(subject)
    return built
