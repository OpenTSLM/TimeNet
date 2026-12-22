"""TimeF task fields shared by the HEARTS connectors."""

from typing import TypedDict

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.types import ClassificationTask, LabelSet, ScalarPredictionTask, Split
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.release import ANSWER_KEY


class TaskFields(TypedDict):
    """The fields common to all TimeF task types."""

    prompt: str
    inputs: tuple[Record, ...]
    split: Split
    metadata: JsonMapping


def task_fields(case: Case, inputs: tuple[Record, ...], prompt: str) -> TaskFields:
    """Common task fields are filled from a HEARTS case.

    Returns:
        The task's inputs, prompt, and identifying details.
    """
    return {
        "prompt": prompt,
        "inputs": inputs,
        "split": Split.TEST,
        "metadata": {"corpus": case.corpus, "task": case.task, "testcase_idx": case.index},
    }


def classification_task(
    case: Case,
    inputs: tuple[Record, ...],
    prompt: str,
    vocabulary: LabelSet,
    *,
    label: str,
) -> ClassificationTask:
    """A classification task is built with a label from the task's label set.

    Returns:
        The task with its expected label.

    Raises:
        TimeNetConnectorError: If the answer is not in the label set.
    """
    if not isinstance(label, str) or label not in case.definition.options:
        raise TimeNetConnectorError(f"HEARTS {case.id} label {label!r} is not one of {list(case.definition.options)}")
    return ClassificationTask(targets=(label,), label_set=vocabulary, **task_fields(case, inputs, prompt))


def scalar_task(
    case: Case, inputs: tuple[Record, ...], prompt: str, *, unit: str | None = None
) -> ScalarPredictionTask:
    """Scalar answers are read in the field order of the task definition.

    Returns:
        The task with numeric targets. List values are expanded in order.
    """
    answer = case.payload[ANSWER_KEY]
    parts = [answer[field] for field in case.definition.fields] if case.definition.fields else [answer]
    values = []
    for part in parts:
        if isinstance(part, list):
            values.extend(float(value) for value in part)
        else:
            values.append(float(part))
    return ScalarPredictionTask(
        targets=tuple(values),
        unit=unit,
        target_name=case.definition.target_name,
        **task_fields(case, inputs, prompt),
    )
