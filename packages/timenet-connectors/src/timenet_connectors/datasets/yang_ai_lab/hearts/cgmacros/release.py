"""Task definitions and prompt templates for HEARTS CGMacros."""

from pathlib import Path

from pydantic.dataclasses import dataclass

from timenet.types import (
    ClassificationTask,
    ForecastingTask,
    ScalarPredictionTask,
    TemporalLocalizationTask,
    TimeSeriesSpec,
    TSEditingTask,
    ureg,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.release import TaskDef, load_prompts, vocabularies


CGM = TimeSeriesSpec(spec_type="cgm", name="Interstitial glucose", unit_value=ureg.Unit("mg/dL"), dtype="float64")

ACTIVITY_CALORIES = TimeSeriesSpec(
    spec_type="activity_calories", name="Activity calories", unit_value=ureg.kilocalorie, dtype="float64"
)

HEART_RATE = TimeSeriesSpec(spec_type="heart_rate", name="Heart rate", unit_value=ureg.Unit("bpm"), dtype="float64")

HELD_OUT_READINGS = 30

MEAL_COLUMNS: tuple[tuple[str, str, str | None], ...] = (
    ("Meal Type", "meal_type", None),
    ("Calories", "calories", "kilocalorie"),
    ("Carbs", "carbs", "gram"),
    ("Protein", "protein", "gram"),
    ("Fat", "fat", "gram"),
    ("Fiber", "fiber", "gram"),
)

PHOTOGRAPHS = ("a.jpg", "b.jpg", "c.jpg", "d.jpg")


@dataclass(frozen=True, kw_only=True)
class GlucoseTaskDef(TaskDef):
    """A task definition for cases with glucose frames as input."""

    frames: tuple[str, ...]
    """The names of the input frames in the case."""
    unit: str | None = None
    """The unit of a scalar answer."""
    separate_subjects: bool = False
    """Whether each frame is a window from a different subject."""
    photographs: bool = False
    """Whether the case holds the meal photographs that the model chooses from."""
    meal_info: bool = False
    """Whether the content of the meal is given to the model."""
    clock_starts_at_meal: bool = False
    """Whether frame times are counted from the start of the meal."""


_FORECAST = GlucoseTaskDef(ForecastingTask, frames=("window_df",))

_FORECAST_WITH_MEAL_INFO = GlucoseTaskDef(ForecastingTask, frames=("window_df",), meal_info=True)

_FORECAST_WITH_REFERENCE = GlucoseTaskDef(ForecastingTask, frames=("reference_cgm_df", "window_df"))

_FORECAST_WITH_REFERENCE_AND_MEAL_INFO = GlucoseTaskDef(
    ForecastingTask, frames=("reference_cgm_df", "window_df"), meal_info=True
)

_IMPUTATION = GlucoseTaskDef(TSEditingTask, frames=("window_df",))

GLUCOSE_COLUMN = "Libre GL"
COLUMN_SPECS = {GLUCOSE_COLUMN: CGM, "CGM (mg/dL)": CGM, "HR": HEART_RATE, "Calories (Activity)": ACTIVITY_CALORIES}
# Benchmark columns with another name than their column in the original recording.
ORIGINAL_COLUMNS = {"CGM (mg/dL)": GLUCOSE_COLUMN}
PHOTOGRAPHS_SOURCE = "image_mapping"
DESCRIPTIONS = {
    "window": "The name of the window in the question.",
    "meal_time": "When the meal the task asks about started.",
    "cgm_mask": "The stretch whose glucose readings the release zeroed and asks the model to impute.",
}

TASKS: dict[str, GlucoseTaskDef] = {
    "cgmacros/a1c_classification": GlucoseTaskDef(
        ClassificationTask,
        frames=("window_df",),
        options=("normal", "prediabetes", "diabetes"),
        target_name="disease_status",
    ),
    "cgmacros/cgm_stat_calculation": GlucoseTaskDef(
        ScalarPredictionTask,
        frames=("cgm",),
        target_name="time_below_and_above_range",
        fields=("below", "above"),
        unit="percent",
    ),
    "cgmacros/fasting_glu_prediction": GlucoseTaskDef(
        ScalarPredictionTask, frames=("window_df",), target_name="fasting_glucose", unit="mg/dL"
    ),
    "cgmacros/iauc_calculation": GlucoseTaskDef(
        ScalarPredictionTask,
        frames=("cgm_df",),
        target_name="postprandial_iauc",
        unit="mg*min/dL",
        clock_starts_at_meal=True,
    ),
    "cgmacros/meal_react_comparison": GlucoseTaskDef(
        ClassificationTask, frames=("A", "B"), options=("A", "B"), target_name="normal_subject", separate_subjects=True
    ),
    "cgmacros/meal_time_localization": GlucoseTaskDef(TemporalLocalizationTask, frames=("window_df",)),
    "cgmacros/meal_forecasting": _FORECAST_WITH_REFERENCE,
    "cgmacros/meal_forecasting_meal_info": _FORECAST_WITH_REFERENCE_AND_MEAL_INFO,
    "cgmacros/meal_forecasting_no_ref": _FORECAST,
    "cgmacros/meal_forecasting_no_ref_meal_info": _FORECAST_WITH_MEAL_INFO,
    "cgmacros/meal_img_classification": GlucoseTaskDef(
        ClassificationTask, frames=("window_df",), options=PHOTOGRAPHS, target_name="chosen_image", photographs=True
    ),
    "cgmacros/non_meal_imputation_calories": _IMPUTATION,
    "cgmacros/non_meal_imputation_cgm_only": _IMPUTATION,
    "cgmacros/non_meal_imputation_hr": _IMPUTATION,
}

PROMPTS = load_prompts(Path(__file__).with_name("prompts.yaml"))
VOCABULARIES = vocabularies(TASKS)
