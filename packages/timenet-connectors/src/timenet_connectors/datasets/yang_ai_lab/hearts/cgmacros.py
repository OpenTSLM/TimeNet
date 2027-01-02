"""The tasks made from CGMacros: glucose classification, statistics, meals, forecasting and imputation."""

from collections.abc import Mapping
from functools import partial
from typing import Any

import numpy as np
import pyarrow as pa

from timenet.dataset import Record, Source
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    Annotation,
    ClassificationTask,
    ForecastingTask,
    ScalarPredictionTask,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    TSEditingTask,
    ureg,
)
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import REPO, REVISION, Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus, OriginalDataset, named_label_set
from timenet_connectors.datasets.yang_ai_lab.hearts.records import (
    US_PER_MINUTE,
    FrameRecord,
    frame_record,
    signal_at_offsets,
)
from timenet_connectors.sources.images import image_signal
from timenet_connectors.time_axes import axis_for_offsets


_GLUCOSE = TimeSeriesSpec(spec_type="cgm", name="Interstitial glucose", unit_value=ureg.Unit("mg/dL"), dtype="float64")
_COLUMN_SPECS = {
    "Libre GL": _GLUCOSE,
    "CGM (mg/dL)": _GLUCOSE,
    "HR": TimeSeriesSpec(spec_type="heart_rate", name="Heart rate", unit_value=ureg.Unit("bpm"), dtype="float64"),
    "Calories (Activity)": TimeSeriesSpec(
        spec_type="activity_calories", name="Activity calories", unit_value=ureg.kilocalorie, dtype="float64"
    ),
}

_ANSWER_READINGS = 30
"""The number of readings in the answer of a forecasting or imputation task, with one reading per minute."""

_MEAL_CONTENT = {
    "Calories": ("calories", "kilocalorie"),
    "Carbs": ("carbs", "gram"),
    "Protein": ("protein", "gram"),
    "Fat": ("fat", "gram"),
    "Fiber": ("fiber", "gram"),
}
"""The annotation key and the unit of each nutrient that the release gives for a meal."""

_DISEASE_STATUS = named_label_set("disease_status", "normal", "prediabetes", "diabetes")
_WINDOWS = ("A", "B")
_NORMAL_SUBJECT = named_label_set("normal_subject", *_WINDOWS)
_PHOTOGRAPHS = ("a.jpg", "b.jpg", "c.jpg", "d.jpg")
_CHOSEN_IMAGE = named_label_set("chosen_image", *_PHOTOGRAPHS)


def _classify_disease_status(case: Case, original: OriginalDataset) -> ClassificationTask:
    window = _glucose_record(case, original, "window_df").record
    return ClassificationTask(targets=(case.answer,), label_set=_DISEASE_STATUS, **case.task_fields(window))


def _calculate_time_out_of_range(case: Case, original: OriginalDataset) -> ScalarPredictionTask:
    window = _glucose_record(case, original, "cgm").record
    return ScalarPredictionTask(
        targets=(case.answer["below"], case.answer["above"]),
        target_name="time_below_and_above_range",
        unit="percent",
        **case.task_fields(window),
    )


def _predict_scalar(
    case: Case, original: OriginalDataset, *, frame: str, target_name: str, unit: str
) -> ScalarPredictionTask:
    window = _glucose_record(case, original, frame).record
    return ScalarPredictionTask(
        targets=(float(case.answer),), target_name=target_name, unit=unit, **case.task_fields(window)
    )


def _find_normal_subject(case: Case, original: OriginalDataset) -> ClassificationTask:
    """Asks which of two windows belongs to the subject without diabetes. The windows are named by annotations.

    Returns:
        The task.

    Raises:
        TimeNetConnectorError: If the answer does not have exactly one normal subject.
    """
    windows = {name: _glucose_record(case, original, name, subject_window=name).record for name in _WINDOWS}
    normal = [name for name, status in case.answer.items() if status == "Normal"]
    if len(normal) != 1:
        raise TimeNetConnectorError(f"{case.id}: expected one normal subject, found {normal}")
    description = "The name of the window in the question."
    return ClassificationTask(
        targets=tuple(normal),
        label_set=_NORMAL_SUBJECT,
        input_annotations=tuple(
            window.annotate(Annotation(key="window", value=name, description=description))
            for name, window in windows.items()
        ),
        **case.task_fields(*windows.values()),
    )


def _locate_meal(case: Case, original: OriginalDataset) -> TemporalLocalizationTask:
    window = _glucose_record(case, original, "window_df").record
    # The release gives the time in minutes from the start of the window.
    meal = TimePoint.micros(round(float(case.answer) * US_PER_MINUTE))
    return TemporalLocalizationTask(targets=(meal,), **case.task_fields(window))


def _choose_photograph(case: Case, original: OriginalDataset) -> ClassificationTask:
    """Asks which of four photographs shows the meal of the window. The photographs are a source of the record."""
    window = _glucose_record(case, original, "window_df")
    images = case.payload["image_mapping"]
    photographs = Source(
        name="image_mapping",
        signals=tuple(image_signal(images[name], name=name) for name in _PHOTOGRAPHS),
        metadata={"source": f"{REPO}@{REVISION}/{case.folder}/{case.path.name}"},
    )
    window.record.sources = (*window.record.sources, photographs)
    return ClassificationTask(
        targets=(case.answer,),
        label_set=_CHOSEN_IMAGE,
        input_annotations=(_mark_meal(window, case.payload["meal_time"]),),
        **case.task_fields(window.record, meal_time=str(case.payload["meal_time"])),
    )


def _forecast(
    case: Case, original: OriginalDataset, *, with_reference: bool = False, with_meal_info: bool = False
) -> ForecastingTask:
    """Asks for the glucose readings after a meal.

    Args:
        case: The case.
        original: The CGMacros release.
        with_reference: Whether the model also gets the first three days of the subject, with all their meals.
        with_meal_info: Whether the model gets the content of the meal.

    Returns:
        The task. Its answer is a record with the readings, on the time axis of the input record.
    """
    frames = ("reference_cgm_df", "window_df") if with_reference else ("window_df",)
    window = _glucose_record(case, original, *frames)
    meal_info, meal_time = case.payload["meal_info"], case.payload["meal_time"]
    meal_us = window.offset_us(meal_time)
    offsets_us = meal_us + np.arange(_ANSWER_READINGS, dtype=np.int64) * US_PER_MINUTE
    window.record.time_span = TimeInterval.micros(0, meal_us + _ANSWER_READINGS * US_PER_MINUTE)

    context: list[Annotation] = []
    if with_reference:
        for meal in case.payload["reference_meal_info_df"].to_dict("records"):
            context += _describe_meal(window, meal, meal["Timestamp"])
    context.append(_mark_meal(window, meal_time))
    question_values = {"meal_time": str(meal_time)}
    if with_meal_info:
        context += _describe_meal(window, meal_info, meal_time)
        question_values["meal_info"] = ", ".join(f"{key}: {value}" for key, value in meal_info.items())
    return ForecastingTask(
        targets=(_answer_record(case, window, offsets_us),),
        input_annotations=tuple(context),
        **case.task_fields(window.record, **question_values),
    )


def _impute(case: Case, original: OriginalDataset) -> TSEditingTask:
    """Asks for the glucose readings that the release set to zero.

    Returns:
        The task. Its answer is a record with the readings, on the time axis of the input record.

    Raises:
        TimeNetConnectorError: If the marked rows are not the readings between the start and the end of the mask.
    """
    window = _glucose_record(case, original, "window_df")
    mask_start, mask_end = case.payload["mask_start"], case.payload["mask_end"]
    masked_times = case.payload["window_df"].loc[case.payload["mask_indices"], "Timestamp"]
    offsets_us = np.array([window.offset_us(time) for time in masked_times], dtype=np.int64)
    if (
        len(offsets_us) != _ANSWER_READINGS
        or offsets_us[0] != window.offset_us(mask_start)
        or offsets_us[-1] != window.offset_us(mask_end)
    ):
        raise TimeNetConnectorError(f"{case.id}: the masked rows must run from {mask_start} to {mask_end}")
    mask = window.record.annotate(
        Annotation(
            key="cgm_mask",
            span=TimeInterval.micros(int(offsets_us[0]), int(offsets_us[-1]) + US_PER_MINUTE),
            description="The stretch whose glucose readings the release zeroed and asks the model to impute.",
        )
    )
    return TSEditingTask(
        targets=(_answer_record(case, window, offsets_us),),
        input_annotations=(mask,),
        **case.task_fields(window.record, mask_start=mask_start, mask_end=mask_end),
    )


def _glucose_record(
    case: Case, original: OriginalDataset, *frames: str, subject_window: str | None = None
) -> FrameRecord:
    """Builds an input record from data frames of a case.

    Args:
        case: The case.
        original: The CGMacros release.
        frames: The names of the frames. Each frame becomes a source of the record.
        subject_window: The name of the window, for cases that compare the windows of two subjects.

    Returns:
        The record and the time of its first sample.
    """
    subject = case.subject("subject_id" if subject_window is None else f"{subject_window}_subject")
    window = frame_record(
        case, {frame: (frame,) for frame in frames}, _COLUMN_SPECS, subject=subject, name=subject_window
    )
    window.record.metadata.update(original.lineage(f"cgmacros-{subject}"))
    return window


def _answer_record(case: Case, window: FrameRecord, offsets_us: np.ndarray) -> Record:
    """Stores the expected glucose readings in a record of their own, so that they are not part of the input.

    Returns:
        The record, with the subject and the start time of the input record.

    Raises:
        TimeNetConnectorError: If the number of readings differs from the number of times.
    """
    if len(case.answer) != len(offsets_us):
        raise TimeNetConnectorError(f"{case.id}: expected {len(offsets_us)} readings, found {len(case.answer)}")
    readings = signal_at_offsets(
        "Libre GL",
        _GLUCOSE,
        axis_for_offsets(offsets_us),
        offsets_us,
        partial(pa.array, case.answer, type=pa.float64()),
    )
    record = Record(
        sources=(Source(name="HEARTS held-out answer", signals=(readings,)),),
        metadata={**window.record.metadata, "source_record_id": f"{case.id}-GT"},
    )
    record.add_annotations(
        annotation
        for annotation in window.record.annotations
        if annotation.key in {"recording_start_local", "subject_id"}
    )
    return record


def _mark_meal(window: FrameRecord, meal_time: Any) -> Annotation:
    return window.record.annotate(
        Annotation(
            key="meal_time",
            span=TimePoint.micros(window.offset_us(meal_time)),
            description="When the meal the task asks about started.",
        )
    )


def _describe_meal(window: FrameRecord, meal: Mapping[str, Any], meal_time: Any) -> tuple[Annotation, ...]:
    """Annotates the type and the nutrients of a meal at the time of the meal."""
    time = TimePoint.micros(window.offset_us(meal_time))
    nutrients = (
        Annotation(key=key, value=float(meal[column]), unit=unit, span=time)
        for column, (key, unit) in _MEAL_CONTENT.items()
    )
    return tuple(
        window.record.add_annotations((Annotation(key="meal_type", value=meal["Meal Type"], span=time), *nutrients))
    )


CGMACROS = HeartsCorpus(
    ParentAlias("cgmacros"),
    {
        "cgmacros/a1c_classification": _classify_disease_status,
        "cgmacros/cgm_stat_calculation": _calculate_time_out_of_range,
        "cgmacros/fasting_glu_prediction": partial(
            _predict_scalar, frame="window_df", target_name="fasting_glucose", unit="mg/dL"
        ),
        "cgmacros/iauc_calculation": partial(
            _predict_scalar, frame="cgm_df", target_name="postprandial_iauc", unit="mg*min/dL"
        ),
        "cgmacros/meal_react_comparison": _find_normal_subject,
        "cgmacros/meal_time_localization": _locate_meal,
        "cgmacros/meal_forecasting": partial(_forecast, with_reference=True),
        "cgmacros/meal_forecasting_meal_info": partial(_forecast, with_reference=True, with_meal_info=True),
        "cgmacros/meal_forecasting_no_ref": _forecast,
        "cgmacros/meal_forecasting_no_ref_meal_info": partial(_forecast, with_meal_info=True),
        "cgmacros/meal_img_classification": _choose_photograph,
        "cgmacros/non_meal_imputation_calories": _impute,
        "cgmacros/non_meal_imputation_cgm_only": _impute,
        "cgmacros/non_meal_imputation_hr": _impute,
    },
)
