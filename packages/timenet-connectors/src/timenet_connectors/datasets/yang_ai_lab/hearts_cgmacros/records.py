"""Glucose windows and meal photographs selected for the HEARTS cases."""

from dataclasses import dataclass

import numpy as np

from timenet.dataset import Source
from timenet.errors import TimeFFormatError
from timenet.types import ForecastingTask, TimeInterval
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.release import COLUMN_SPECS, HELD_OUT_READINGS, PHOTOGRAPHS
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, frame_times_us, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import FrameLayout, TimedRecord, frame_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import US_PER_MINUTE
from timenet_connectors.sources.images import image_signal


_LAYOUT = FrameLayout(COLUMN_SPECS, ("Timestamp", "Time (min)"), ("timestamp_min",))


@dataclass(frozen=True)
class GlucoseMask:
    """The positions and timestamps of the glucose readings to be hidden."""

    rows: np.ndarray
    offsets_us: np.ndarray

    @classmethod
    def from_case(cls, case: Case, origin_us: int) -> "GlucoseMask":
        """The mask bounds and row labels are checked against the input timestamps.

        Returns:
            The positions and times of the 30 rows, including both bounds.

        Raises:
            TimeFFormatError: If the bounds or row labels do not match the 30 selected readings.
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
            raise TimeFFormatError(
                f"HEARTS {case.id} mask_indices must identify all {HELD_OUT_READINGS} rows in the mask interval in order"
            )
        return cls(positions, times[positions] - origin_us)


def case_records(case: Case) -> tuple[TimedRecord, ...]:
    """Comparison windows are kept in separate records. Forecast frames share a time axis.

    Returns:
        The input records and their local time origins in microseconds.

    Raises:
        TimeFFormatError: If a frame key is invalid.
    """
    keys = tuple(key for key in case.definition.inputs if isinstance(key, str))
    if not keys or len(keys) != len(case.definition.inputs):
        raise TimeFFormatError(f"{case.id}: expected CGMacros frame names")
    if case.task == "meal_react_comparison":
        return tuple(_window(case, (key,), name=key) for key in keys)
    built = _window(case, keys)
    if case.task == "meal_img_classification":
        built.record.sources = (*built.record.sources, _images_source(case))
    if case.definition.task_type is ForecastingTask:
        record, origin_us = built
        meal_us = local_timestamp_us(case.payload["meal_time"]) - origin_us
        record.time_span = TimeInterval.micros(0, meal_us + HELD_OUT_READINGS * US_PER_MINUTE)
    return (built,)


def _window(case: Case, keys: tuple[str, ...], *, name: str | None = None) -> TimedRecord:
    subject = case.subject(f"{name}_subject" if name is not None else "subject_id")
    frames: dict[tuple[str, ...], object] = {(key,): case.payload[key] for key in keys}
    built = frame_record(case, name, frames, _LAYOUT, subject=subject)
    built.record.metadata["parent_record"] = f"cgmacros-{subject}"
    return built


def _images_source(case: Case) -> Source:
    """The four meal photographs are stored as image signals in one source."""
    mapping = case.payload["image_mapping"]
    signals = tuple(image_signal(mapping[name], name=name) for name in PHOTOGRAPHS)
    return Source(name="image_mapping", signals=signals)
