"""Task definitions and prompt templates for HEARTS COUGHVID."""

from pathlib import Path

from pydantic.dataclasses import dataclass

from timenet.types import ClassificationTask, ScalarPredictionTask
from timenet_connectors.datasets.yang_ai_lab.hearts.release import AudioTaskDef, Waveform, load_prompts, vocabularies


_YES_NO = ("true", "false")

_COUGHVID = Waveform(("audio",), rate=("sr",))


@dataclass(frozen=True, kw_only=True)
class CoughvidTaskDef(AudioTaskDef):
    """A task definition for cases with one cough recording as input."""

    @property
    def answer_is_boolean(self) -> bool:
        """Whether the release gives the answer as a boolean value."""
        return self.options == _YES_NO


def _yes_or_no(target_name: str) -> CoughvidTaskDef:
    return CoughvidTaskDef(ClassificationTask, waveform=_COUGHVID, options=_YES_NO, target_name=target_name)


TASKS: dict[str, CoughvidTaskDef] = {
    "coughvid/cough_detection_good_qual": _yes_or_no("has_cough"),
    "coughvid/cough_detection_poor_qual": _yes_or_no("has_cough"),
    "coughvid/covid_status_classification": _yes_or_no("is_covid"),
    "coughvid/diagnosis_classification": CoughvidTaskDef(
        ClassificationTask,
        waveform=_COUGHVID,
        options=("upper_infection", "lower_infection", "obstructive_disease", "COVID-19", "healthy_cough"),
        target_name="diagnosis",
    ),
    "coughvid/health_status_classification": _yes_or_no("is_healthy"),
    "coughvid/mfcc_mean_std": CoughvidTaskDef(
        ScalarPredictionTask, waveform=_COUGHVID, target_name="mfcc_mean_std", fields=("mfcc_mean", "mfcc_std")
    ),
}

PROMPTS = load_prompts(Path(__file__).with_name("prompts.yaml"))
VOCABULARIES = vocabularies(TASKS)
