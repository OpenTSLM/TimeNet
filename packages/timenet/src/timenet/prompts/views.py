"""Views on top of Tasks and task related data, filtered by what prompt rendering should be able to see."""

from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from fractions import Fraction

import pint

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, RegularAxis, TimeAxis
from timenet.errors import TimeFValidationError
from timenet.types import (
    Annotation,
    Span,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    TimeSpan,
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
