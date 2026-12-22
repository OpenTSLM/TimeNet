"""Task definitions and prompt templates for HEARTS Coswara."""

from pathlib import Path

from pydantic.dataclasses import dataclass

from timenet.types import ClassificationTask
from timenet_connectors.datasets.yang_ai_lab.hearts.release import TaskDef, Waveform, load_prompts, vocabularies


SYMPTOM_NAMES: dict[str, str] = {
    "cough": "Cough",
    "fever": "Fever",
    "cold": "Cold",
    "diarrhoea": "Diarrhoea",
    "loss_of_smell": "Loss of smell",
    "mp": "Muscle pain",
    "st": "Sore throat",
    "bd": "Breathing difficulty",
    "ftg": "Fatigue",
}

_COVID = ("healthy", "covid_positive")

_COSWARA = Waveform(("data", "signal"), rate=("data", "sr"))
AUDIO_QUALITY_DESCRIPTION = "The Coswara annotators' rating of the recording's audio quality."


@dataclass(frozen=True, kw_only=True)
class CoswaraTaskDef(TaskDef):
    """A task definition for cases with a recording, survey symptoms, or both as input."""

    waveform: Waveform | None = None
    """``None`` for a case that gives the model only the survey symptoms."""
    symptoms: bool = False
    """Whether the survey symptoms of the participant are given to the model."""


TASKS: dict[str, CoswaraTaskDef] = {
    "coswara/audio_classification": CoswaraTaskDef(
        ClassificationTask, waveform=_COSWARA, options=("speech", "cough", "breathing")
    ),
    "coswara/cough_covid_status_classification": CoswaraTaskDef(ClassificationTask, waveform=_COSWARA, options=_COVID),
    "coswara/cough_covid_status_classification_with_symptoms": CoswaraTaskDef(
        ClassificationTask, waveform=_COSWARA, options=_COVID, symptoms=True
    ),
    "coswara/cough_covid_status_classification_symptoms_only": CoswaraTaskDef(
        ClassificationTask, options=_COVID, symptoms=True
    ),
    "coswara/speech_covid_status_classification": CoswaraTaskDef(ClassificationTask, waveform=_COSWARA, options=_COVID),
}

PROMPTS = load_prompts(Path(__file__).with_name("prompts.yaml"))
VOCABULARIES = vocabularies(TASKS)
