"""Build the input records selected by CGMacros benchmark cases."""

from typing import Any, cast

from timenet.dataset import Source
from timenet.types import ForecastingTask, TimeInterval
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.release import COLUMN_SPECS, HELD_OUT_READINGS, PHOTOGRAPHS
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import FrameLayout, TimedRecord, frame_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import US_PER_MINUTE
from timenet_connectors.sources.images import image_signal


_LAYOUT = FrameLayout(COLUMN_SPECS, ("Timestamp", "Time (min)"), ("timestamp_min",))


def case_records(case: Case) -> tuple[TimedRecord, ...]:
    """Build CGMacros windows, combining reference and forecast frames when required.

    Returns:
        Input records with their source origins.
    """
    inputs: list[TimedRecord] = []
    entries = cast("tuple[str | tuple[str, ...], ...]", case.definition.inputs)
    for entry in entries:
        frames: dict[tuple[str, ...], Any] = {}
        if isinstance(entry, tuple):
            name = None
            frames.update(((key,), case.payload[key]) for key in entry)
        else:
            name = entry if len(entries) > 1 else None
            frames[entry,] = case.payload[entry]
        subject = case.subject(f"{name}_subject" if name is not None else "subject_id")
        built = frame_record(case, name, frames, _LAYOUT, subject=subject)
        built.record.metadata["parent_record"] = f"cgmacros-{subject}"
        if case.task == "meal_img_classification":
            built.record.sources = (*built.record.sources, _images_source(case))
        inputs.append(built)
    if case.definition.task_type is ForecastingTask:
        record, origin_us = inputs[0]
        meal_us = local_timestamp_us(case.payload["meal_time"]) - origin_us
        record.time_span = TimeInterval.micros(0, meal_us + HELD_OUT_READINGS * US_PER_MINUTE)
    return tuple(inputs)


def _images_source(case: Case) -> Source:
    """Build the Source holding the four meal photographs as image Signals.

    Returns:
        The image source.
    """
    mapping = case.payload["image_mapping"]
    signals = tuple(image_signal(mapping[name], name=name) for name in PHOTOGRAPHS)
    return Source(name="image_mapping", signals=signals)
