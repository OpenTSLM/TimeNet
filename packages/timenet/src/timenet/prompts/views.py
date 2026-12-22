"""Views on top of Tasks and task related data, filtered by what prompt rendering should be able to see."""

from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Literal, NamedTuple, TypeAlias, assert_never

import pint

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, RegularAxis, TimeAxis
from timenet.errors import TimeFValidationError
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    ForecastingTask,
    Label,
    LabelSet,
    LocalizationMode,
    ScalarPredictionTask,
    Span,
    StepInterval,
    StepPoint,
    StepSpan,
    Task,
    TemporalLocalizationTask,
    TextHandle,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    TimeSpan,
    TSCorrespondenceTask,
    TSEditingTask,
    TSGenerationTask,
    read_value,
    ureg,
    us_to_seconds,
)
from timenet.types.clock import US_PER_S
from timenet.types.handles import NumpyArray


@dataclass(frozen=True, slots=True)
class TimePointView:
    """A point on the Record's timeline."""

    at_us: int
    """Microseconds since the Record's origin."""

    @property
    def at_s(self) -> float:
        """Seconds since the Record's origin."""
        return us_to_seconds(self.at_us)


@dataclass(frozen=True, slots=True)
class TimeIntervalView:
    """A half-open range on the Record's timeline."""

    start_us: int
    """Microseconds since the Record's origin."""
    end_us: int
    """Microseconds since the Record's origin, exclusive."""

    @property
    def start_s(self) -> float:
        """Seconds since the Record's origin."""
        return us_to_seconds(self.start_us)

    @property
    def end_s(self) -> float:
        """Seconds since the Record's origin, exclusive."""
        return us_to_seconds(self.end_us)

    @property
    def duration_s(self) -> float:
        """The length in seconds."""
        return us_to_seconds(self.end_us - self.start_us)


@dataclass(frozen=True, slots=True)
class AnnotationView:
    """One selected input annotation, with its raw values."""

    key: str
    value: str | tuple[str, ...] | bool | int | float | None
    """The annotation's text, the items of a text list, a number, or ``None`` for a marker."""
    unit: pint.Unit | None = None
    description: str | None = None
    span: TimePointView | TimeIntervalView | None = None
    """The span, cut to the task's time scope, or ``None`` without a span."""


@dataclass(frozen=True, slots=True, eq=False)
class SignalView:
    """One Signal of an input Record, cut to the task's scope."""

    scoped_signal: Signal
    """The Signal's values in the scope, without annotations or metadata. Its times stay on the Record's timeline."""
    annotations: tuple[AnnotationView, ...]
    """The selected input annotations on this Signal."""

    @property
    def name(self) -> str:
        """The Signal's name."""
        return self.scoped_signal.name

    @property
    def spec(self) -> TimeSeriesSpec:
        """What the values measure: quantity, unit, dtype and categories."""
        return self.scoped_signal.spec

    @property
    def n_values(self) -> int:
        """The number of values in the scope."""
        return self.scoped_signal.n_values

    @property
    def time_axis(self) -> TimeAxis:
        """The time axis of the values in the scope, on the Record's timeline."""
        return self.scoped_signal.time_axis

    @property
    def sampling_rate_hz(self) -> int | float | None:
        """Values per second, as an int if it is whole, or ``None`` if the Signal is not sampled regularly."""
        axis = self.time_axis
        if not isinstance(axis, RegularAxis):
            return None
        rate = Fraction(US_PER_S) / axis.period_us
        return rate.numerator if rate.denominator == 1 else float(rate)

    @property
    def span(self) -> TimeIntervalView | None:
        """Where the values in the scope lie, or ``None`` for an ordinal Signal."""
        span = self.scoped_signal.span_us
        return None if span is None else TimeIntervalView(start_us=span[0], end_us=span[1])


@dataclass(frozen=True, slots=True)
class SourceView:
    """One Source of an input Record that has a Signal in the scope, itself or in a child Source."""

    name: str
    signals: tuple[SignalView, ...]
    """The Signals of this Source that are in the scope, without those of its child Sources."""
    child_sources: tuple["SourceView", ...]
    """The child Sources that have a Signal in the scope."""
    annotations: tuple[AnnotationView, ...]
    """The selected input annotations on this Source."""

    def walk_sources(self) -> Iterator["SourceView"]:
        """Yield this Source and the Sources below it, depth first."""
        yield self
        for child in self.child_sources:
            yield from child.walk_sources()


@dataclass(frozen=True, slots=True)
class RecordView:
    """One input Record."""

    sources: tuple[SourceView, ...]
    """The top-level Sources that have a Signal in the scope. Each holds its own child Sources."""
    annotations: tuple[AnnotationView, ...]
    """The selected input annotations on the Record, and on its Sources and Signals that are not in the scope."""

    @property
    def signals(self) -> tuple[SignalView, ...]:
        """The Signals of all Sources, depth first."""
        return tuple(signal for top in self.sources for source in top.walk_sources() for signal in source.signals)


def build_record_view(record: Record, scope: Span | None, selected_annotations: Sequence[Annotation]) -> RecordView:
    """Build the view of one Record for a task's scope.

    Each Signal is cut to the scope and stripped of annotations and metadata. Each selected annotation that the
    Record holds sits with its owner: a Signal, a Source, or the Record itself for annotations on parts that are
    not in the scope. The Record ignores the selected annotations that it does not hold.

    Args:
        record: The Record.
        scope: The task's scope, or ``None`` for the whole Record.
        selected_annotations: The annotations that the task selects as input.

    Returns:
        The view, with the Sources that have a Signal in the scope, nested as in the Record.

    Raises:
        TimeFValidationError: If the scope is a point, names a Signal with no value in it, or a selected annotation
            lies outside it, or an annotation holds blank text.
    """
    if scope is not None and scope.is_point:
        raise TimeFValidationError("a task scoped to a point names no range of its inputs")
    unclaimed = list(selected_annotations)
    scope_applies = isinstance(scope, TimeInterval) and any(
        signal.is_selected_by(scope) for signal in record.walk_signals()
    )
    record_scope = scope if scope_applies else None
    sources: list[SourceView] = []
    # Sources and Signals sorted by name, as Record.walk_signals() orders them, so that the order does not
    # depend on how a connector listed them.
    for source in sorted(record.sources, key=lambda source: source.name):
        source_view = _build_source_view(source, scope, record_scope, unclaimed)
        if source_view is not None:
            sources.append(source_view)
    annotations = _claim_annotations(unclaimed, record.walk_annotations())
    return RecordView(sources=tuple(sources), annotations=_build_annotation_views(annotations, record_scope))


def _build_source_view(
    source: Source, scope: Span | None, record_scope: TimeInterval | None, unclaimed: list[Annotation]
) -> SourceView | None:
    """Build the view of a Source and its child Sources, or ``None`` if none of them has a Signal in the scope."""
    signals: list[SignalView] = []
    # Sorted by name, as Record.walk_signals() orders them.
    for original_signal in sorted(source.signals, key=lambda signal: signal.name):
        scoped_signal = _cut_signal_to_scope(original_signal, scope)
        if scoped_signal is None:
            continue
        annotations = _claim_annotations(unclaimed, original_signal.annotations)
        signals.append(
            SignalView(
                scoped_signal=_build_stripped_signal(scoped_signal),
                annotations=_build_annotation_views(annotations, record_scope),
            )
        )
    children: list[SourceView] = []
    for child in sorted(source.sources, key=lambda child: child.name):
        child_view = _build_source_view(child, scope, record_scope, unclaimed)
        if child_view is not None:
            children.append(child_view)
    if not signals and not children:
        return None
    annotations = _claim_annotations(unclaimed, source.annotations)
    return SourceView(
        name=source.name,
        signals=tuple(signals),
        child_sources=tuple(children),
        annotations=_build_annotation_views(annotations, record_scope),
    )


def _claim_annotations(unclaimed: list[Annotation], owned: Iterable[Annotation]) -> list[Annotation]:
    """Remove the annotations in ``unclaimed`` that ``owned`` holds, compared by identity, and return them."""
    if not unclaimed:
        # Early out when nothing is left to claim.
        return []
    # Annotations compare by value, so two equal occurrences on different owners are told apart by identity.
    owned_ids = {id(annotation) for annotation in owned}
    claimed = [annotation for annotation in unclaimed if id(annotation) in owned_ids]
    unclaimed[:] = [annotation for annotation in unclaimed if id(annotation) not in owned_ids]
    return claimed


def _build_annotation_views(
    annotations: Iterable[Annotation], record_scope: TimeInterval | None = None
) -> tuple[AnnotationView, ...]:
    """Build the views of the selected annotations, with their spans cut to ``record_scope``."""
    return tuple(
        AnnotationView(
            key=annotation.key,
            value=_read_annotation_value(annotation),
            unit=None if annotation.unit is None else ureg.Unit(annotation.unit),
            description=annotation.description,
            span=_scoped_annotation_span(annotation, record_scope),
        )
        for annotation in annotations
    )


def _scoped_annotation_span(
    annotation: Annotation, scope: TimeInterval | None
) -> TimePointView | TimeIntervalView | None:
    """Cut an annotation's span to the time scope. Raise if it lies outside."""
    span = annotation.span
    if span is None:
        return None
    if scope is not None and (span.start_us >= scope.end_us or span.exclusive_end <= scope.start_us):
        raise TimeFValidationError(
            f"the task selects annotation {annotation.key!r} as input, but its span {span!r} lies outside the "
            f"task's scope {scope!r}"
        )
    start_us = span.start_us if scope is None else max(span.start_us, scope.start_us)
    if isinstance(span, TimePoint):
        return TimePointView(at_us=start_us)
    end_us = span.end_us if scope is None else min(span.end_us, scope.end_us)
    return TimeIntervalView(start_us=start_us, end_us=end_us)


def _read_annotation_value(annotation: Annotation) -> str | tuple[str, ...] | bool | int | float | None:
    key = annotation.key
    value = read_value(annotation.value)
    if isinstance(value, list):
        if not value:
            raise TimeFValidationError(f"input annotation {key!r} holds an empty text list")
        return tuple(_non_blank(item, f"an item of input annotation {key!r}") for item in value)
    if isinstance(value, str):
        return _non_blank(value, f"input annotation {key!r}")
    return value


def _cut_signal_to_scope(signal: Signal, scope: Span | None) -> Signal | None:
    if scope is None:
        return signal
    if not signal.is_selected_by(scope):
        return None
    if isinstance(scope, TimeSpan):
        if signal.is_ordinal:
            return None
        if not signal.overlaps_with(scope):
            if scope.time_series is None:
                return None
            raise TimeFValidationError(
                f"the task's scope names Signal {signal.name!r}, which has no value in the scope"
            )
    return signal.slice(scope, clip=True)


def _build_stripped_signal(signal: Signal) -> Signal:
    """Copy a scoped Signal without annotations or metadata. Its times stay on the Record's timeline."""
    axis = signal.time_axis
    time_offsets = NumpyArray(signal.time_offsets_us()) if isinstance(axis, IrregularAxis) else None
    return Signal.from_loader(
        spec=signal.spec,
        time_axis=axis,
        name=signal.name,
        loader=signal._values,
        n_values=signal.n_values,
        time_offsets_loader=time_offsets,
    )


def _non_blank(text: str, what: str) -> str:
    """Return the text, or raise if it holds only whitespace. ``what`` names it in the error."""
    if not text.strip():
        raise TimeFValidationError(f"{what} is blank")
    return text


@dataclass(frozen=True, slots=True)
class StepPointView:
    """One value position of an ordinal Signal."""

    at: int


@dataclass(frozen=True, slots=True)
class StepIntervalView:
    """A half-open range of value positions of an ordinal Signal."""

    start: int
    stop: int
    """Exclusive."""

    @property
    def n_steps(self) -> int:
        """The number of steps."""
        return self.stop - self.start


SpanView: TypeAlias = TimePointView | TimeIntervalView | StepPointView | StepIntervalView
"""A point or a half-open range, on the Record's timeline or in the steps of one Signal."""


@dataclass(frozen=True, slots=True)
class LabelSetView:
    """The task's label set."""

    name: str | None
    """The label set's ``name`` annotation."""
    description: str | None
    """The label set's ``description`` annotation."""
    multi_label: bool
    labels: tuple[Label, ...]


PromptTask: TypeAlias = (
    ClassificationTask
    | AnswerTask
    | ScalarPredictionTask
    | TemporalLocalizationTask
    | ForecastingTask
    | TSEditingTask
    | TSGenerationTask
    | TSCorrespondenceTask
)
"""The task types that prompt renderers support."""


@dataclass(frozen=True, slots=True)
class TaskInputView:
    """What a renderer sees for the input of any task type. A subclass for each task type adds additional fields."""

    scope: TimeIntervalView | StepIntervalView | None
    """The task's scope, or ``None`` if the task sees its whole input Records."""
    input_records: tuple[RecordView, ...]
    """The input Records, in the task's order."""
    dataset_annotations: tuple[AnnotationView, ...]
    """Selected annotations on the dataset this task is from."""
    prompt: str | None
    """The task's own prompt."""


@dataclass(frozen=True, slots=True)
class ClassificationInputView(TaskInputView):
    """What a renderer sees for the input of a classification task."""

    label_set: LabelSetView


@dataclass(frozen=True, slots=True)
class AnswerInputView(TaskInputView):
    """What a renderer sees for the input of an answer task. It has no fields beyond the shared ones."""


@dataclass(frozen=True, slots=True)
class ScalarPredictionInputView(TaskInputView):
    """The quantity and unit are given without the expected values."""

    target_name: str | None
    unit: pint.Unit | None


@dataclass(frozen=True, slots=True)
class TemporalLocalizationInputView(TaskInputView):
    """The localization mode is given without the expected spans."""

    mode: LocalizationMode


@dataclass(frozen=True, slots=True)
class ForecastingInputView(TaskInputView):
    """What a renderer sees for the input of a forecasting task. It has no fields beyond the shared ones."""


@dataclass(frozen=True, slots=True)
class TSEditingInputView(TaskInputView):
    """What a renderer sees for the input of an editing task. It has no fields beyond the shared ones."""


@dataclass(frozen=True, slots=True)
class TSGenerationInputView(TaskInputView):
    """What a renderer sees for the input of a generation task. It has no fields beyond the shared ones."""


@dataclass(frozen=True, slots=True)
class TSCorrespondenceInputView(TaskInputView):
    """The choices are kept in the order supplied by the task."""

    candidates: tuple[RecordView, ...]


@dataclass(frozen=True, slots=True)
class CandidateMatch:
    """A match is identified by its one-based position in the candidate list."""

    number: int
    channel: str | None = None
    """The name of the matched Signal, or ``None`` if the whole candidate is matched."""


@dataclass(frozen=True, slots=True)
class SpanTargetView:
    """A span of the expected reply is given with the names of the Signals that it applies to."""

    span: SpanView
    channels: tuple[str, ...]
    """Empty if the span applies to the whole Record."""


TargetView: TypeAlias = (
    str | bool | int | float | RecordView | SignalView | SpanTargetView | CandidateMatch | AnnotationView
)
"""One item of the expected reply."""


@dataclass(frozen=True, slots=True)
class TaskTargetView:
    """Reply items are kept in task order, including mixed sequences of signals and spans."""

    input_view: TaskInputView
    targets: tuple[TargetView, ...]
    """Text for a label or an answer, and a view or a number for each target of another kind."""
    rationale: str | None

    def text_targets_or_raise(self) -> tuple[str, ...]:
        """Text targets are returned for renderers that accept only labels and answers.

        Returns:
            The targets, if each of them is text.

        Raises:
            TimeFValidationError: If a target is not text.
        """
        texts = []
        for target in self.targets:
            if not isinstance(target, str):
                raise TimeFValidationError(
                    f"this renderer writes only text targets, but the reply has a target of type "
                    f"{type(target).__name__}"
                )
            texts.append(target)
        return tuple(texts)


class BuiltView(NamedTuple):
    """The input view and the target view of a task."""

    input_view: TaskInputView
    """The input view of the task."""
    target_view: TaskTargetView


def build_view(task: Task) -> BuiltView:
    """Build separate input and target views for a task.

    Each input Record is built with :func:`build_record_view`. The selected annotations that no input Record holds
    are the dataset's.

    Args:
        task: The task.

    Returns:
        The input view and the target view.

    Raises:
        TimeFValidationError: If the task is of another type or not in a dataset, or breaks a rule of the view
            that the dataset does not check.
    """
    if not isinstance(task, PromptTask):
        raise TimeFValidationError(f"unsupported prompt task type: {type(task).__name__}")
    if task._id is None:
        raise TimeFValidationError(
            "the view takes a task in a dataset, which checked the task when it was added; "
            "add the task to a dataset first"
        )
    _check_task(task)
    scope = task.scope
    records = tuple(build_record_view(record, scope, task.input_annotations) for record in task.inputs)
    if scope is not None and not any(record.signals for record in records):
        raise TimeFValidationError(f"the task's scope {scope!r} covers no input signal")
    shared_attributes = {
        "scope": _build_interval_view(scope),
        "input_records": records,
        "dataset_annotations": _build_annotation_views(_dataset_annotations(task)),
        "prompt": _read_text(task.prompt, "prompt"),
    }
    task_view: TaskInputView
    targets: tuple[TargetView, ...]
    if isinstance(task, ClassificationTask):
        task_view = ClassificationInputView(**shared_attributes, label_set=_build_label_set_view(task.label_set))
        targets = _target_texts(task, "label")
    elif isinstance(task, AnswerTask):
        task_view = AnswerInputView(**shared_attributes)
        targets = _target_texts(task, "answer")
    elif isinstance(task, ScalarPredictionTask):
        task_view = ScalarPredictionInputView(
            **shared_attributes,
            target_name=task.target_name,
            unit=ureg.Unit(task.unit) if task.unit is not None else None,
        )
        targets = _build_target_views(task)
    elif isinstance(task, TemporalLocalizationTask):
        task_view = TemporalLocalizationInputView(**shared_attributes, mode=task.mode)
        targets = _build_target_views(task, spans_are_targets=True)
    elif isinstance(task, ForecastingTask):
        task_view = ForecastingInputView(**shared_attributes)
        targets = _build_target_views(task)
    elif isinstance(task, TSEditingTask):
        task_view = TSEditingInputView(**shared_attributes)
        targets = _build_target_views(task)
    elif isinstance(task, TSGenerationTask):
        task_view = TSGenerationInputView(**shared_attributes)
        targets = _build_target_views(task)
    elif isinstance(task, TSCorrespondenceTask):
        task_view = TSCorrespondenceInputView(**shared_attributes, candidates=_build_candidate_views(task))
        targets = _candidate_matches(task)
    else:
        assert_never(task)
    target_view = TaskTargetView(task_view, targets, _read_text(task.rationale, "rationale"))
    return BuiltView(input_view=task_view, target_view=target_view)


def _check_task(task: PromptTask) -> None:
    """Reject a task without an input Record or a prompt."""
    if not task.inputs and task.prompt is None:
        raise TimeFValidationError("the task needs an input Record or a prompt")


def _dataset_annotations(task: PromptTask) -> list[Annotation]:
    """Return the selected annotations that are not held by an input Record or a candidate Record.

    These annotations are those of the dataset.
    """
    shown = (*task.inputs, *task.candidate_records) if isinstance(task, TSCorrespondenceTask) else task.inputs
    held = {id(annotation) for record in shown for annotation in record.walk_annotations()}
    return [annotation for annotation in task.input_annotations if id(annotation) not in held]


def _build_interval_view(scope: Span | None) -> TimeIntervalView | StepIntervalView | None:
    """Build the view of the task's scope."""
    if isinstance(scope, TimeInterval):
        return TimeIntervalView(start_us=scope.start_us, end_us=scope.end_us)
    if isinstance(scope, StepInterval):
        return StepIntervalView(start=scope.start, stop=scope.stop)
    return None


def _build_target_views(task: PromptTask, *, spans_are_targets: bool = False) -> tuple[TargetView, ...]:
    """The targets are built in task order. Target annotations are built if the task has no targets.

    Args:
        task: The task.
        spans_are_targets: Whether a span is an answer of the task, as in a localization task.

    Returns:
        The view of each target.

    Raises:
        TimeFValidationError: If a target is a span and spans are not answers of the task.
    """
    if task.targets is None:
        return _build_annotation_views(task.target_annotations)
    views = []
    for value in task.targets:
        if isinstance(value, Span) and not spans_are_targets:
            raise TimeFValidationError(
                f"a {type(task).__name__} has a span as a target, but a span is an answer only in a "
                "TemporalLocalizationTask"
            )
        views.append(_target_item(value))
    return tuple(views)


def _build_candidate_views(task: TSCorrespondenceTask) -> tuple[RecordView, ...]:
    """Each candidate Record is built whole, with the selected annotations that it holds.

    Returns:
        The view of each candidate Record, in task order.

    Raises:
        TimeFValidationError: If the task has no candidate Records.
    """
    if not task.candidate_records:
        raise TimeFValidationError("a correspondence prompt needs explicit candidate records")
    return tuple(build_record_view(record, None, task.input_annotations) for record in task.candidate_records)


def _candidate_matches(task: TSCorrespondenceTask) -> tuple[CandidateMatch, ...]:
    """Each match is resolved against the choices shown in the input.

    The task checks that each Record or Signal target belongs to its candidate Records.

    Returns:
        The match of each target, in task order.

    Raises:
        TimeFValidationError: If a candidate Record is listed twice, if a target is not a Record or a Signal, or if
            another Signal of the same candidate has the name of a matched Signal.
    """
    if task.targets is None:
        raise TimeFValidationError("correspondence targets must refer to candidate records or signals")
    task.check_targets()
    choices: dict[int, CandidateMatch] = {}
    shared_names: set[int] = set()
    for number, record in enumerate(task.candidate_records, start=1):
        if id(record) in choices:
            raise TimeFValidationError("a correspondence prompt has duplicate candidate records")
        choices[id(record)] = CandidateMatch(number)
        signals = tuple(record.walk_signals())
        name_counts = Counter(signal.name for signal in signals)
        for signal in signals:
            choices[id(signal)] = CandidateMatch(number, signal.name)
            if name_counts[signal.name] > 1:
                shared_names.add(id(signal))
    matches = []
    for value in task.targets:
        if id(value) not in choices:
            raise TimeFValidationError("correspondence targets must refer to candidate records or signals")
        if id(value) in shared_names:
            match = choices[id(value)]
            raise TimeFValidationError(
                f"candidate {match.number} has more than one Signal named {match.channel!r}, so a reply cannot "
                "name the matched Signal"
            )
        matches.append(choices[id(value)])
    return tuple(matches)


def _target_item(value: object) -> TargetView:
    """Only the values needed for the reply are exposed to the renderer."""
    if isinstance(value, Record):
        return build_record_view(value, None, ())
    if isinstance(value, Signal):
        return SignalView(_build_stripped_signal(value), ())
    if isinstance(value, TimeSpan):
        channels = tuple(signal.name for signal in value.time_series or ())
        return SpanTargetView(_build_span_view(value), channels)
    if isinstance(value, StepSpan):
        return SpanTargetView(_build_span_view(value), (value.time_series.name,))
    if isinstance(value, bool | int | float):
        return value
    if isinstance(value, TextHandle):
        return _non_blank(value.read(), "a reply")
    raise TimeFValidationError(f"unsupported prompt target: {type(value).__name__}")


def _build_span_view(span: Span) -> SpanView:
    """Build the view of a span of any of the four span classes."""
    if isinstance(span, TimePoint):
        return TimePointView(at_us=span.start_us)
    if isinstance(span, TimeInterval):
        return TimeIntervalView(start_us=span.start_us, end_us=span.end_us)
    if isinstance(span, StepPoint):
        return StepPointView(at=span.start)
    if isinstance(span, StepInterval):
        return StepIntervalView(start=span.start, stop=span.stop)
    raise TimeFValidationError(f"unsupported span: {type(span).__name__}")


def _read_text(text: TextHandle | None, what: str) -> str | None:
    """Read the task's prompt or rationale, if it has one."""
    if text is None:
        return None
    return _non_blank(text.read(), f"the task's {what}")


def _build_label_set_view(label_set: LabelSet) -> LabelSetView:
    """Build the view of a label set, with the text of its ``name`` and ``description`` annotations."""
    texts: dict[str, str] = {}
    for annotation in label_set.annotations:
        key = annotation.key
        if key not in {"name", "description"}:
            continue
        if key in texts:
            raise TimeFValidationError(f"the label set has more than one {key!r} annotation")
        if not isinstance(annotation.value, TextHandle):
            raise TimeFValidationError(
                f"the label set's {key!r} annotation must hold text, got {type(annotation.value).__name__}"
            )
        texts[key] = _non_blank(annotation.value.read(), f"the label set's {key!r} annotation")
    return LabelSetView(
        name=texts.get("name"),
        description=texts.get("description"),
        multi_label=label_set.multi_label,
        labels=tuple(label_set.labels),
    )


def _target_texts(task: PromptTask, what: Literal["label", "answer"]) -> tuple[str, ...]:
    """Read the task's targets or its target annotations as text."""
    if task.targets is not None:
        values = list(task.targets)
    else:
        values = [annotation.value for annotation in task.target_annotations]
    texts = []
    for value in values:
        if not isinstance(value, TextHandle):
            raise TimeFValidationError(f"each {what} must be text, got {type(value).__name__}")
        texts.append(_non_blank(value.read(), f"an {what}" if what == "answer" else f"a {what}"))
    return tuple(texts)
