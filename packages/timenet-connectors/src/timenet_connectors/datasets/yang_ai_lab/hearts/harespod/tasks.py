"""HARESPOD tasks with ranking and pairing answers."""

import json

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, Task, TSCorrespondenceTask
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.records import CaseRecords
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.release import PROMPTS, WindowTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.release import ANSWER_KEY
from timenet_connectors.datasets.yang_ai_lab.hearts.tasks import task_fields


def convert_case(case: Case[WindowTaskDef], records: CaseRecords) -> Task:
    """Ranking and pairing answers are checked against the case's records.

    Returns:
        The task with its ranking or ordered matches.

    Raises:
        TimeNetConnectorError: If a ranking is not a full ordering or a pairing is not one-to-one.
    """
    inputs = tuple(built.record for built in records.inputs.values())
    shared = task_fields(case, inputs, PROMPTS[case.directory].substitute())
    if case.definition.task_type is TSCorrespondenceTask:
        pool = tuple(built.record for built in records.candidates.values())
        return TSCorrespondenceTask(candidate_records=pool, targets=_matches(case, records), **shared)
    answer = case.payload[ANSWER_KEY]
    if (
        not isinstance(answer, list)
        or not all(isinstance(label, str) for label in answer)
        or sorted(answer) != sorted(records.inputs)
    ):
        raise TimeNetConnectorError(f"HEARTS {case.id} answer {answer!r} must order {list(records.inputs)}")
    return AnswerTask(targets=(json.dumps(answer),), **shared)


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
