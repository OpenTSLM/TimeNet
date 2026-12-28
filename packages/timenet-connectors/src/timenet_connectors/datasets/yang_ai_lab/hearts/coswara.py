"""The tasks made from Coswara: sound types and COVID-19 status, from audio and survey symptoms."""

from functools import partial

from timenet.dataset import Record
from timenet.types import Annotation, ClassificationTask, LabelSet
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, TaskFields
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus, OriginalDataset, named_label_set
from timenet_connectors.datasets.yang_ai_lab.hearts.records import audio_record


_SOUND_TYPE = named_label_set("sound_type", "speech", "cough", "breathing")
_COVID_STATUS = named_label_set("covid_status", "healthy", "covid_positive")

_SYMPTOM_NAMES = {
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
"""The full names of the survey answers, which the release names by abbreviations."""


def _classify_recording(case: Case, original: OriginalDataset, *, labels: LabelSet) -> ClassificationTask:
    return ClassificationTask(
        targets=(case.answer,),
        label_set=labels,
        **_task_fields_with_participant(case, original, _recording(case, original)),
    )


def _classify_recording_with_symptoms(case: Case, original: OriginalDataset) -> ClassificationTask:
    recording = _recording(case, original)
    return ClassificationTask(
        targets=(case.answer,),
        label_set=_COVID_STATUS,
        input_annotations=tuple(recording.add_annotations(_symptom_annotations(case))),
        **_task_fields_with_participant(case, original, recording, symptoms=_symptom_text(case)),
    )


def _classify_symptoms(case: Case, original: OriginalDataset) -> ClassificationTask:
    """Asks for the COVID-19 status without a recording. The symptoms are stored on the task."""
    task = ClassificationTask(
        targets=(case.answer,),
        label_set=_COVID_STATUS,
        **_task_fields_with_participant(case, original, symptoms=_symptom_text(case)),
    )
    for annotation in _symptom_annotations(case):
        task.annotate(annotation)
    return task


def _task_fields_with_participant(
    case: Case, original: OriginalDataset, *inputs: Record, **question_values: str
) -> TaskFields:
    """Fills the shared task fields and name the participant of the survey in the metadata."""
    fields = case.task_fields(*inputs, **question_values)
    participant = original.lineage(f"coswara-{case.subject()}")
    fields["metadata"] = {
        **fields["metadata"],
        "parent_dataset": participant["parent_dataset"],
        "parent_participant": participant["parent_record"],
    }
    return fields


def _recording(case: Case, original: OriginalDataset) -> Record:
    data = case.payload["data"]
    record = audio_record(case, ("data", "signal"), rate_hz=data["sr"], subject=case.subject())
    record.annotate(
        Annotation(
            key="audio_quality",
            value=int(data["quality"]),
            description="The Coswara annotators' rating of the recording's audio quality.",
        )
    )
    record.metadata.update(original.lineage(f"coswara-{case.subject()}-{case.payload['audio_type']}"))
    return record


def _symptom_annotations(case: Case) -> list[Annotation]:
    """Describes each symptom. A prompt can show the key of an annotation, so the key is the full name."""
    return [
        Annotation(
            key=_SYMPTOM_NAMES[key].lower().replace(" ", "_"),
            value=bool(reported),
            description=f"{_SYMPTOM_NAMES[key]}, as reported in the Coswara survey.",
        )
        for key, reported in case.payload["symptoms"].items()
    ]


def _symptom_text(case: Case) -> str:
    symptoms = case.payload["symptoms"].items()
    return ", ".join(f"{_SYMPTOM_NAMES[key]}: {'yes' if reported else 'no'}" for key, reported in symptoms)


_classify_covid_status = partial(_classify_recording, labels=_COVID_STATUS)

COSWARA = HeartsCorpus(
    ParentAlias("coswara"),
    {
        "coswara/audio_classification": partial(_classify_recording, labels=_SOUND_TYPE),
        "coswara/cough_covid_status_classification": _classify_covid_status,
        "coswara/cough_covid_status_classification_with_symptoms": _classify_recording_with_symptoms,
        "coswara/cough_covid_status_classification_symptoms_only": _classify_symptoms,
        "coswara/speech_covid_status_classification": _classify_covid_status,
    },
)
