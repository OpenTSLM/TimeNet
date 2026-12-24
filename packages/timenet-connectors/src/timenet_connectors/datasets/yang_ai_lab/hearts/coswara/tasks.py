"""Classification tasks with symptom data from the Coswara survey."""

from pydantic import TypeAdapter

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, ClassificationTask
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.release import (
    PROMPTS,
    SYMPTOM_NAMES,
    VOCABULARIES,
    CoswaraTaskDef,
    symptom_annotation_key,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.release import ANSWER_KEY, BooleanValue
from timenet_connectors.datasets.yang_ai_lab.hearts.tasks import classification_task


_SYMPTOMS_ADAPTER = TypeAdapter(dict[str, BooleanValue])


def convert_case(case: Case[CoswaraTaskDef], inputs: tuple[Record, ...], participant: Record) -> ClassificationTask:
    """Symptoms are attached to the input record or, for survey-only cases, to the task."""
    flags = []
    values = {}
    if case.definition.symptoms:
        symptoms = _symptoms(case, participant)
        values["symptoms"] = ", ".join(
            f"{SYMPTOM_NAMES[key]}: {'yes' if value else 'no'}" for key, value in symptoms.items()
        )
        flags = [
            Annotation(
                key=symptom_annotation_key(key),
                value=value,
                description=f"{SYMPTOM_NAMES[key]}, as reported in the Coswara survey.",
            )
            for key, value in symptoms.items()
        ]
    task = classification_task(
        case,
        inputs,
        PROMPTS[case.directory].substitute(values),
        VOCABULARIES[case.directory],
        label=case.payload[ANSWER_KEY],
    )
    if inputs:
        task.input_annotations = tuple(inputs[0].add_annotations(flags))
    else:
        for flag in flags:
            task.annotate(flag)
    return task


def _symptoms(case: Case[CoswaraTaskDef], participant: Record) -> dict[str, bool]:
    """Symptoms listed in the benchmark are compared with the Coswara survey.

    Returns:
        Boolean symptom values in benchmark order.

    Raises:
        TimeNetConnectorError: If a symptom is unknown, missing from the survey, or inconsistent.
    """
    symptoms = _SYMPTOMS_ADAPTER.validate_python(case.payload["symptoms"])
    for key, reported in symptoms.items():
        # The pinned survey uses "True" for selected symptoms and empty cells for all other symptoms.
        value = participant.metadata.get(key)
        if key not in SYMPTOM_NAMES or not isinstance(value, str) or value not in {"True", ""}:
            raise TimeNetConnectorError(f"{case.id}: unexpected Coswara symptom {key}={value!r}")
        if reported != (value == "True"):
            raise TimeNetConnectorError(f"{case.id}: symptom {key} differs from the original participant metadata")
    return symptoms
