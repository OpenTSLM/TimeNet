"""Attach Coswara symptom context to benchmark classification tasks."""

from pydantic import TypeAdapter

from timenet.dataset import Record
from timenet.errors import TimeFFormatError
from timenet.types import Annotation, ClassificationTask
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import ANSWER_KEY, BooleanValue
from timenet_connectors.datasets.yang_ai_lab.hearts_core.tasks import classification_task
from timenet_connectors.datasets.yang_ai_lab.hearts_coswara.release import PROMPTS, SYMPTOM_NAMES, VOCABULARIES


_SYMPTOMS_ADAPTER = TypeAdapter(dict[str, BooleanValue])


def convert_case(case: Case, inputs: tuple[Record, ...], participant: Record) -> ClassificationTask:
    """Build a Coswara task with symptoms on its input record or on the task itself.

    Returns:
        The classification task.
    """
    flags = []
    values = {}
    if "symptoms" in case.task:
        symptoms = _symptoms(case, participant)
        values["symptoms"] = ", ".join(
            f"{SYMPTOM_NAMES[key]}: {'yes' if value else 'no'}" for key, value in symptoms.items()
        )
        flags = [Annotation(key=key, value=value, description=SYMPTOM_NAMES[key]) for key, value in symptoms.items()]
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


def _symptoms(case: Case, participant: Record) -> dict[str, bool]:
    """The benchmark flags are checked against the original Coswara survey.

    Returns:
        Validated symptoms in source order.

    Raises:
        TimeFFormatError: If a source field is missing, unknown or inconsistent.
    """
    symptoms = _SYMPTOMS_ADAPTER.validate_python(case.payload["symptoms"])
    for key, reported in symptoms.items():
        # The pinned survey uses "True" for selected symptoms and empty cells for all other symptoms.
        value = participant.metadata.get(key)
        if key not in SYMPTOM_NAMES or not isinstance(value, str) or value not in {"True", ""}:
            raise TimeFFormatError(f"{case.id}: unexpected Coswara symptom {key}={value!r}")
        if reported != (value == "True"):
            raise TimeFFormatError(f"{case.id}: symptom {key} differs from the original participant metadata")
    return symptoms
