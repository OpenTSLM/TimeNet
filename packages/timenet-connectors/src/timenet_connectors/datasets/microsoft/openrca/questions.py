"""Reads the OpenRCA questions and builds their reference answers."""

from collections import defaultdict
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from datetime import datetime
import json
from pathlib import Path

from pydantic import BaseModel, Field
import yaml

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.types import TimeInterval
from timenet.types.clock import seconds_to_us, unix_us
from timenet_connectors.datasets.microsoft.openrca_telemetry import Deployment, RecordingDay
from timenet_connectors.sources.readers import CsvDataReader, DataRow


_INCIDENT_SECONDS = 30 * 60
# The final second is included after timestamps are rounded down by the OpenRCA sampler.
_SAMPLED_SECONDS = _INCIDENT_SECONDS + 1
_TIME_TOLERANCE_SECONDS = 60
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
    """The components and reasons that are valid answers for one deployment."""

    notes: tuple[str, ...]
    """Facts about the system that help to choose between the components."""
    components: tuple[str, ...]
    reasons: tuple[str, ...]


class _CandidateLists(BaseModel, extra="forbid"):
    bank: Candidates = Field(alias="Bank")
    market: Candidates = Field(alias="Market")
    telecom: Candidates = Field(alias="Telecom")

    def for_deployment(self, system: Deployment) -> Candidates:
        if system == Deployment.BANK:
            return self.bank
        if system == Deployment.TELECOM:
            return self.telecom
        if system in {Deployment.MARKET_1, Deployment.MARKET_2}:
            return self.market
        raise TimeNetConnectorError(f"No OpenRCA candidates for {system}")


CANDIDATES = _CandidateLists.model_validate(yaml.safe_load(Path(__file__).with_name("candidates.yaml").read_text()))


class _Query(DataRow):
    task_index: str
    instruction: str
    scoring_points: str


@dataclass(frozen=True)
class IncidentWindow:
    """The half hour that a question asks about."""

    start_unix_s: int

    def relative_to(self, record: Record) -> TimeInterval:
        """Returns this window as an interval on the timeline of the recording.

        Returns:
            The incident interval, including as much of the final second as was recorded.

        Raises:
            TimeNetConnectorError: If the clock or any of the half hour is missing.
        """
        origin = record.start_time.timestamp
        span = record.time_span
        if origin is None or span is None:
            raise TimeNetConnectorError(f"OpenRCA recording {record.id} has no clock or time span")
        start_us = seconds_to_us(self.start_unix_s) - unix_us(origin)
        if start_us < span.start_us or start_us + seconds_to_us(_INCIDENT_SECONDS) > span.end_us:
            raise TimeNetConnectorError(f"Incident at {self.start_unix_s} lies outside recording {record.id}")
        end_us = min(start_us + seconds_to_us(_SAMPLED_SECONDS), span.end_us)
        return TimeInterval.micros(start_us, end_us)


def _local_time(unix_seconds: int) -> datetime:
    try:
        return datetime.fromtimestamp(unix_seconds, RecordingDay.zone)
    except (ValueError, OverflowError, OSError) as exc:
        raise TimeNetConnectorError(f"Invalid OpenRCA Unix timestamp {unix_seconds}") from exc


class _Fault(DataRow):
    timestamp: int
    level: str
    reason: str
    component: str
    datetime: str

    @property
    def window(self) -> IncidentWindow:
        return IncidentWindow(self.timestamp - self.timestamp % _INCIDENT_SECONDS)

    def validate_timestamp(self, location: str) -> None:
        local = _local_time(self.timestamp).strftime("%Y-%m-%d %H:%M:%S")
        if local != self.datetime:
            raise TimeNetConnectorError(
                f"{location}: timestamp {self.timestamp} gives {local}, expected {self.datetime}"
            )

    def answer(self, fields: tuple[str, ...]) -> dict[str, str]:
        values = {_TIME: self.datetime, _COMPONENT: self.component, _REASON: self.reason}
        return {key: values[key] for key in fields}


@dataclass(frozen=True)
class QuestionMetadata:
    """The source row, requested fields and time tolerance of one question."""

    system: Deployment
    source_row: int
    upstream_task_index: str
    requested_fields: list[str]
    time_tolerance_seconds: int | None

    def to_metadata(self) -> JsonMapping:
        """Returns the fields as task metadata, without the ones that are not set."""
        return {key: value for key, value in asdict(self).items() if value is not None}


@dataclass(frozen=True)
class Question:
    """One row of query.csv with the checked answer for its half hour."""

    prompt: str
    target: str
    window: IncidentWindow
    metadata: QuestionMetadata

    @property
    def day(self) -> RecordingDay:
        """The deployment and local date of the recording that this question refers to."""
        date = _local_time(self.window.start_unix_s).strftime("%Y_%m_%d")
        return RecordingDay(self.metadata.system, date)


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


def questions(query_file: Path, record_file: Path, system: Deployment) -> Iterator[Question]:
    """Reads, checks and yields the questions of one deployment in source order.

    Yields:
        The validated questions for one deployment.

    Raises:
        TimeNetConnectorError: If the question and fault files disagree.
    """
    allowed = CANDIDATES.for_deployment(system)
    faults = list(CsvDataReader(record_file, _Fault).iter_rows())
    queries = list(CsvDataReader(query_file, _Query).iter_rows())
    if not faults or len(faults) != len(queries):
        raise TimeNetConnectorError(f"{query_file}: {len(queries)} questions for {len(faults)} faults")
    windows: dict[IncidentWindow, list[_Fault]] = defaultdict(list)
    for index, fault in enumerate(faults):
        if fault.component not in allowed.components or fault.reason not in allowed.reasons:
            raise TimeNetConnectorError(f"{record_file} row {index}: unknown component or reason")
        fault.validate_timestamp(f"{record_file} row {index}")
        windows[fault.window].append(fault)
    for index, (query, fault) in enumerate(zip(queries, faults, strict=True)):
        location = f"{query_file} row {index}"
        if query.task_index not in _FIELDS or not query.instruction.strip():
            raise TimeNetConnectorError(f"{location}: missing instruction or unknown task {query.task_index!r}")
        fields = _FIELDS[query.task_index]
        metadata = QuestionMetadata(
            system=system,
            source_row=index,
            upstream_task_index=query.task_index,
            requested_fields=list(fields),
            time_tolerance_seconds=_TIME_TOLERANCE_SECONDS if _TIME in fields else None,
        )
        window = fault.window
        target = _target(query, windows[window], fields, location)
        yield Question(query.instruction, target, window, metadata)
