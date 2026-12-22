"""HARESPOD tasks with ranking and pairing answers."""

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, AnswerTask, Task, TSCorrespondenceTask
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.records import CaseRecords
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.release import PROMPTS, WindowTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.release import ANSWER_KEY
from timenet_connectors.datasets.yang_ai_lab.hearts.tasks import task_fields


_SEGMENT_DESCRIPTION = "The name of the segment in the question."


def convert_case(case: Case[WindowTaskDef], records: CaseRecords) -> Task:
    """Ranking and pairing answers are checked against the case's records.

    The input segments are named for the model with the annotation ``segment``. A ranking is
    stored as the segment names from the highest altitude to the lowest, separated by commas.

    Returns:
        The task with its ranking or ordered matches.

    Raises:
        TimeNetConnectorError: If a ranking is not a full ordering or a pairing is not one-to-one.
    """
    inputs = tuple(built.record for built in records.inputs.values())
    shared = task_fields(case, inputs, PROMPTS[case.directory].substitute())
    names = tuple(
        built.record.annotate(Annotation(key="segment", value=name, description=_SEGMENT_DESCRIPTION))
        for name, built in records.inputs.items()
    )
    if case.definition.task_type is TSCorrespondenceTask:
        pool = tuple(built.record for built in records.candidates.values())
        return TSCorrespondenceTask(
            candidate_records=pool, targets=_matches(case, records), input_annotations=names, **shared
        )
    answer = case.payload[ANSWER_KEY]
    if (
        not isinstance(answer, list)
        or not all(isinstance(label, str) for label in answer)
        or sorted(answer) != sorted(records.inputs)
    ):
        raise TimeNetConnectorError(f"HEARTS {case.id} answer {answer!r} must order {list(records.inputs)}")
    return AnswerTask(targets=(", ".join(answer),), input_annotations=names, **shared)


def _matches(case: Case[WindowTaskDef], records: CaseRecords) -> tuple[Record, ...]:
    answer = case.payload[ANSWER_KEY]
    if (
        not isinstance(answer, dict)
        or answer.keys() != records.inputs.keys()
        or not all(isinstance(label, str) for label in answer.values())
        or sorted(answer.values()) != sorted(records.candidates)
    ):
        raise TimeNetConnectorError(
            f"HEARTS {case.id} answer {answer!r} must pair each input and candidate exactly once"
        )
    return tuple(records.candidates[answer[label]].record for label in records.inputs)
