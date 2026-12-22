"""Task definitions and prompt templates for HEARTS HARESPOD."""

from pathlib import Path

from pydantic.dataclasses import dataclass

from timenet.types import AnswerTask, TimeSeriesSpec, TSCorrespondenceTask, ureg
from timenet_connectors.datasets.yang_ai_lab.hearts.release import TaskDef, load_prompts


RESPIRATION_NORM = TimeSeriesSpec(
    spec_type="respiration_norm", name="Respiration (min-max scaled)", unit_value=ureg.dimensionless, dtype="float64"
)

SPO2_NORM = TimeSeriesSpec(
    spec_type="spo2_norm", name="Oxygen saturation (min-max scaled)", unit_value=ureg.dimensionless, dtype="float64"
)

HEART_RATE_NORM = TimeSeriesSpec(
    spec_type="heart_rate_norm", name="Heart rate (min-max scaled)", unit_value=ureg.dimensionless, dtype="float64"
)


@dataclass(frozen=True, kw_only=True)
class WindowTaskDef(TaskDef):
    """A task definition for cases with windows of one recording as input."""

    windows: str
    """The case field that holds the input windows."""
    candidates: str | None = None
    """The case field that holds the candidate windows of a pairing task."""


_RANKING = WindowTaskDef(AnswerTask, windows="segment_dfs")

COLUMN_SPECS = {"rsp": RESPIRATION_NORM, "spo": SPO2_NORM, "hr": HEART_RATE_NORM}
# The labels are listed in the order used in the benchmark questions.
WINDOW_NAMES = {
    "segment_dfs": {"A": "A", "B": "B", "C": "C"},
    "respiration_dfs": {"A": "respiration_A", "B": "respiration_B"},
    "hr_dfs": {"1": "hr_1", "2": "hr_2"},
    "spo_dfs": {"1": "spo_1", "2": "spo_2"},
}

TASKS: dict[str, WindowTaskDef] = {
    "harespod/altitude_ranking_respiration": _RANKING,
    "harespod/altitude_ranking_spo2": _RANKING,
    "harespod/hr_resp_pairing": WindowTaskDef(TSCorrespondenceTask, windows="respiration_dfs", candidates="hr_dfs"),
    "harespod/spo2_resp_pairing": WindowTaskDef(TSCorrespondenceTask, windows="respiration_dfs", candidates="spo_dfs"),
}

PROMPTS = load_prompts(Path(__file__).with_name("prompts.yaml"))
