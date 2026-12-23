"""The OpenRCA questions are checked against the fault records and the published scoring points."""

from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from pydantic import BaseModel

from timenet.errors import TimeNetConnectorError
from timenet_connectors.sources.readers import CsvDataReader, DataRow


_ZONE = ZoneInfo("Asia/Shanghai")
_TIME = "root cause occurrence datetime"
_COMPONENT = "root cause component"
_REASON = "root cause reason"
# These fields are read in this order by the evaluator, even inside a JSON object.
_FIELDS = {
    "task_1": (_TIME,),
    "task_2": (_REASON,),
    "task_3": (_COMPONENT,),
    "task_4": (_TIME, _REASON),
    "task_5": (_TIME, _COMPONENT),
    "task_6": (_COMPONENT, _REASON),
    "task_7": (_TIME, _COMPONENT, _REASON),
}


class Candidates(BaseModel):
    """The allowed answers are taken from the system prompt for each deployment."""

    components: tuple[str, ...]
    reasons: tuple[str, ...]


class _Query(DataRow):
    task_index: str
    instruction: str
    scoring_points: str


class _Fault(DataRow):
    timestamp: int
    level: str
    reason: str
    component: str
    datetime: str

    @property
    def window(self) -> int:
        return self.timestamp - self.timestamp % 1800

    def answer(self, fields: tuple[str, ...]) -> dict[str, str]:
        values = {_TIME: self.datetime, _COMPONENT: self.component, _REASON: self.reason}
        return {key: values[key] for key in fields}


@dataclass(frozen=True)
class Question:
    """One row of query.csv with the checked answer for its half hour."""

    row: int
    task_index: str
    prompt: str
    target: str
    start: int
    fields: tuple[str, ...]

    @property
    def day(self) -> str:
        """The event date is expressed in the source timezone."""
        return datetime.fromtimestamp(self.start, _ZONE).strftime("%Y_%m_%d")

    @property
    def asks_time(self) -> bool:
        """A one-minute tolerance is used only for time questions."""
        return _TIME in self.fields


def _target(query: _Query, faults: list[_Fault], fields: tuple[str, ...], location: str) -> str:
    answers = {}
    expected = []
    for number, fault in enumerate(faults, 1):
        label = "only" if len(faults) == 1 else f"{number}-th"
        answer = fault.answer(fields)
        for key, value in answer.items():
            if key == _TIME:
                expected.append(f"The {label} root cause occurrence time is within 1 minutes (i.e., <=1min) of {value}")
            else:
                expected.append(f"The {label} predicted {key} is {value}")
        answers[str(number)] = answer
    if expected != query.scoring_points.splitlines():
        raise TimeNetConnectorError(f"{location}: scoring points disagree with record.csv")
    return json.dumps(answers, ensure_ascii=False, separators=(",", ":"))


def questions(query_file: Path, record_file: Path, allowed: Candidates) -> Iterator[Question]:
    """Questions are yielded in the order expected by the official file evaluator.

    Yields:
        The validated questions for one deployment.

    Raises:
        TimeNetConnectorError: If the question and fault files disagree.
    """
    faults = list(CsvDataReader(record_file, _Fault).iter_rows())
    queries = list(CsvDataReader(query_file, _Query).iter_rows())
    if not faults or len(faults) != len(queries):
        raise TimeNetConnectorError(f"{query_file}: {len(queries)} questions for {len(faults)} faults")
    windows: dict[int, list[_Fault]] = defaultdict(list)
    for index, fault in enumerate(faults):
        if fault.component not in allowed.components or fault.reason not in allowed.reasons:
            raise TimeNetConnectorError(f"{record_file} row {index}: unknown component or reason")
        if datetime.fromtimestamp(fault.timestamp, _ZONE).strftime("%Y-%m-%d %H:%M:%S") != fault.datetime:
            raise TimeNetConnectorError(f"{record_file} row {index}: inconsistent timestamp")
        windows[fault.window].append(fault)
    for index, (query, fault) in enumerate(zip(queries, faults, strict=True)):
        location = f"{query_file} row {index}"
        if query.task_index not in _FIELDS or not query.instruction.strip():
            raise TimeNetConnectorError(f"{location}: missing instruction or unknown task {query.task_index!r}")
        fields = _FIELDS[query.task_index]
        target = _target(query, windows[fault.window], fields, location)
        yield Question(index, query.task_index, query.instruction, target, fault.window, fields)
