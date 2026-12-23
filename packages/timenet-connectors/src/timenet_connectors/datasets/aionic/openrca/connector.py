"""OpenRCA tasks with selected measurements in the model input."""

from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from enum import StrEnum
from pathlib import Path
from typing import TypeAlias

from pydantic import TypeAdapter, ValidationError

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    US_PER_S,
    Annotation,
    AnswerTask,
    ClassificationTask,
    LabelSet,
    Split,
    Task,
    TimeInterval,
    read_value,
)
from timenet.types.clock import unix_us
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.aionic.openrca.metrics import select_metrics
from timenet_connectors.datasets.microsoft.openrca_telemetry import RecordingDay


_HISTORY_US = 30 * 60 * US_PER_S


class _Field(StrEnum):
    TIME = "root cause occurrence datetime"
    COMPONENT = "root cause component"
    REASON = "root cause reason"


_OPTIONS = {_Field.COMPONENT: "components", _Field.REASON: "reasons"}
_RootCause: TypeAlias = dict[_Field, str]
_IncidentAnnotations: TypeAlias = dict[TimeInterval, Annotation]
_ANSWERS = TypeAdapter(dict[str, _RootCause])


@dataclass(frozen=True)
class _Question:
    text: str
    target: str
    fields: tuple[_Field, ...]
    answers: list[_RootCause]
    incident: TimeInterval

    @classmethod
    def read(cls, task: Task) -> "_Question":
        if not isinstance(task, AnswerTask) or task.split != Split.TEST or len(task.inputs) != 1:
            raise TimeNetConnectorError(f"Expected a single-record OpenRCA test question at task {task.id}")
        text = read_value(task.prompt)
        target = read_value(task.targets[0]) if task.targets and len(task.targets) == 1 else None
        if not text or not isinstance(target, str):
            raise TimeNetConnectorError(f"Missing OpenRCA prompt or answer for task {task.id}")
        windows = [a.span for a in task.input_annotations if a.key == "incident_window"]
        if len(windows) != 1 or not isinstance(windows[0], TimeInterval):
            raise TimeNetConnectorError(f"Expected one incident window for task {task.id}")
        try:
            answers = _ANSWERS.validate_json(target)
        except ValidationError as exc:
            raise TimeNetConnectorError(f"Invalid OpenRCA answer at task {task.id}: {exc}") from exc
        if list(answers) not in (["1"], ["1", "2"]):
            raise TimeNetConnectorError(f"Unexpected root cause numbering at task {task.id}")
        fields = tuple(answers["1"])
        if not fields or any(list(a) != task.metadata.get("requested_fields") for a in answers.values()):
            raise TimeNetConnectorError(f"Unexpected answer fields at task {task.id}")
        return cls(text, target, fields, list(answers.values()), windows[0])

    @property
    def classification(self) -> bool:
        return len(self.answers) == 1 and len(self.fields) == 1 and self.fields[0] in _OPTIONS

    def prompt(self) -> str:
        fields = ", ".join(f'"{key}"' for key in self.fields)
        clock = " Use local YYYY-MM-DD HH:MM:SS for times." if _Field.TIME in self.fields else ""
        return (
            f'{self.text}\n\nReturn a JSON object numbered "1", "2" and so on, one entry per root cause. '
            f"Use these keys in order in each entry: {fields}.{clock}"
        )


@dataclass(frozen=True)
class _Observation:
    scope: TimeInterval
    captions: tuple[Annotation, ...]

    @classmethod
    def select(cls, record: Record, incident: TimeInterval) -> "_Observation":
        span = record.time_span
        if span is None or incident.start_us < span.start_us or incident.end_us > span.end_us:
            raise TimeNetConnectorError(f"Incident outside OpenRCA recording {record.id}")
        start = max(span.start_us, incident.start_us - _HISTORY_US)
        window = TimeInterval.micros(start, incident.end_us)
        signals = tuple(s for s in record.signals if s.overlaps_with(window))
        if not any(s.overlaps_with(incident) for s in signals):
            raise TimeNetConnectorError(f"No selected measurements during {incident} on recording {record.id}")
        # Only selected metrics were imported. Each series is clipped to the recording window
        # independently because sampling can start late or stop early.
        captions = tuple(a for s in signals for a in s.annotations if a.key == "metric")
        return cls(window, captions)


def _origin(record: Record) -> datetime:
    origin = record.start_time.timestamp
    if origin is None:
        raise TimeNetConnectorError(f"Missing clock for recording {record.id}")
    seconds, micros = divmod(unix_us(origin), US_PER_S)
    return datetime.fromtimestamp(seconds, RecordingDay.zone) + timedelta(microseconds=micros)


@dataclass(frozen=True)
class _Day:
    record: Record
    context: tuple[Annotation, ...]
    options: dict[_Field, Annotation]
    windows: _IncidentAnnotations

    @classmethod
    def read(cls, record: Record) -> "_Day":
        facts = {a.key: a for a in record.annotations if a.span is None}
        missing = {"deployment", *_OPTIONS.values()} - facts.keys()
        if missing:
            raise TimeNetConnectorError(f"Missing {sorted(missing)} for recording {record.id}")
        origin = _origin(record)
        clock = record.annotate(
            Annotation("clock", value=f"Signal offsets are relative to {origin.isoformat(sep=' ')}.")
        )
        context = [facts["deployment"], clock]
        if "topology" in facts:
            context.append(facts["topology"])
        options = {key: facts[name] for key, name in _OPTIONS.items()}
        windows: _IncidentAnnotations = {}
        # Marker annotations are given a value so the basic renderer shows the time.
        annotations = []
        for annotation in record.annotations:
            if annotation.key == "incident_window":
                span = annotation.span
                if not isinstance(span, TimeInterval) or span in windows:
                    raise TimeNetConnectorError(f"Invalid or duplicate incident on recording {record.id}")
                start = origin + timedelta(microseconds=span.start_us)
                value = f"Starts at {start:%Y-%m-%d %H:%M:%S} local time. Earlier points provide context."
                windows[span] = replace(annotation, value=value)
                annotations.append(windows[span])
            else:
                annotations.append(annotation)
        record.annotations = tuple(annotations)
        return cls(record, tuple(context), options, windows)

    def task(self, source: Task, question: _Question) -> Task:
        data = _Observation.select(self.record, question.incident)
        if question.incident not in self.windows:
            raise TimeNetConnectorError(f"Missing incident for task {source.id}")
        context = [*data.captions, *self.context, self.windows[question.incident]]
        metadata = {**source.metadata, "parent_task_id": source.id}
        if question.classification:
            field = question.fields[0]
            options = read_value(self.options[field].value)
            if not isinstance(options, list) or not options:
                raise TimeNetConnectorError(f"Missing options for task {source.id}")
            return ClassificationTask(
                inputs=(self.record,),
                scope=data.scope,
                input_annotations=context,
                prompt=question.text,
                split=Split.TEST,
                targets=question.answers[0][field],
                label_set=LabelSet(options),
                metadata=metadata,
            )
        context.extend(self.options[key] for key in question.fields if key in _OPTIONS)
        return AnswerTask(
            inputs=(self.record,),
            scope=data.scope,
            input_annotations=context,
            prompt=question.prompt(),
            split=Split.TEST,
            targets=question.target,
            metadata=metadata,
        )


class DirectOpenRCAConnector(BaseConnector[None]):
    """OpenRCA is adapted for direct time-series input without an agent."""

    def download(self, cache_dir: Path) -> None:
        """All inputs are provided by the pinned OpenRCA release."""

    # ruff: ignore[unused-method-argument] (all inputs are supplied by the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Only the fixed panel of signals is imported, with a new task for each question.

        Returns:
            The test questions with incident-specific time-series inputs.

        Raises:
            TimeNetConnectorError: If a parent question cannot be matched to a recording.
        """
        parent = context.parents[ParentAlias("benchmark")]
        dataset = TimeFDataset(metadata=self.metadata())
        metrics = {m.signal.id: m.caption for record in parent.iter_records() for m in select_metrics(record)}
        imported = dataset.import_from(parent, signals=metrics)
        for parent_id, signal in imported.signals.items():
            signal.annotate(Annotation("metric", value=metrics[parent_id]))
        days = {RecordingDay.from_record(r): _Day.read(r) for r in dataset.records}
        if not days or len(days) != len(dataset.records):
            raise TimeNetConnectorError("Missing or duplicate OpenRCA recording days")
        tasks = []
        for task in parent.iter_tasks():
            question = _Question.read(task)
            day = RecordingDay.from_record(task.inputs[0])
            if day not in days:
                raise TimeNetConnectorError(f"No selected metrics for {day}")
            tasks.append(days[day].task(task, question))
        if not tasks:
            raise TimeNetConnectorError("No OpenRCA questions in the benchmark")
        dataset.add_tasks(tasks)
        return dataset


CONNECTOR = DirectOpenRCAConnector
