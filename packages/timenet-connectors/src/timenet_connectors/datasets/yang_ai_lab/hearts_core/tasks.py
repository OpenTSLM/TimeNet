"""Construct task fields shared by the HEARTS children."""

from typing import TypedDict

from timenet.dataset import Record
from timenet.errors import TimeFFormatError
from timenet.json import JsonMapping
from timenet.types import ClassificationTask, LabelSet, ScalarPredictionTask, Split
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import ANSWER_KEY


class TaskFields(TypedDict):
    """The shared constructor arguments are passed to each task with keyword unpacking."""

    prompt: str
    inputs: tuple[Record, ...]
    split: Split
    metadata: JsonMapping


def task_fields(case: Case, inputs: tuple[Record, ...], prompt: str) -> TaskFields:
    """Build a case's task identity, inputs, prompt, and metadata.

    Returns:
        Fields accepted by every TimeF task type.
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
    """Build a classification task and check its answer vocabulary.

    Returns:
        The classification task.

    Raises:
        TimeFFormatError: If the answer is not an allowed label.
    """
    if not isinstance(label, str) or label not in case.definition.options:
        raise TimeFFormatError(f"HEARTS {case.id} label {label!r} is not one of {list(case.definition.options)}")
    return ClassificationTask(targets=(label,), label_set=vocabulary, **task_fields(case, inputs, prompt))


def scalar_task(
    case: Case, inputs: tuple[Record, ...], prompt: str, *, unit: str | None = None
) -> ScalarPredictionTask:
    """Flatten a scalar answer in the task definition's field order.

    Returns:
        The scalar prediction task.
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
