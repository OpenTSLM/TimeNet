"""Text helpers that the default prompt renderers share."""

from collections.abc import Callable, Iterable, Mapping
import dataclasses
from decimal import Decimal
import random

import pint

from timenet.errors import TimeFValidationError
from timenet.prompts.render import PromptBuilder
from timenet.prompts.views import (
    AnnotationView,
    CandidateMatch,
    ClassificationInputView,
    LabelSetView,
    LocationView,
    RecordView,
    ScalarInputView,
    SignalView,
    TaskInputView,
    TaskTargetView,
    TimeIntervalView,
    TimePointView,
)
from timenet.types import ureg


def as_separate_lines(items: Iterable[object]) -> str:
    """Return each item as text on a line of its own."""
    return "\n".join(str(item) for item in items)


def render_annotation_line(item: AnnotationView) -> str:
    """Write an annotation as one line, such as ``age_band: 38-52``.

    A number gets its unit's symbol, such as ``weight: 70 kg``. A text list starts on the next line, with
    one numbered line per item. A marker is its key alone. The span is not written.

    Returns:
        The annotation as text.

    Raises:
        TimeFValidationError: If a list item holds a line break, which would read as two items.
    """
    value = item.value
    if value is None:
        return item.key
    if isinstance(value, tuple):
        if any("\n" in entry for entry in value):
            raise TimeFValidationError(f"input annotation {item.key!r} has an item with a line break")
        return f"{item.key}:\n" + "\n".join(f"{number}. {entry}" for number, entry in enumerate(value, start=1))
    symbol = render_unit_symbol(item.unit)
    return f"{item.key}: {value}" + (f" {symbol}" if symbol else "")


def render_seconds(microseconds: int) -> str:
    """Write a time in seconds, exact to the microsecond and without an exponent, such as ``12345.678``."""
    return format(Decimal(microseconds).scaleb(-6).normalize(), "f")


def render_unit_symbol(unit: pint.Unit | None, custom_unit_symbols: Mapping[pint.Unit, str] | None = None) -> str:
    """Return a unit's symbol, such as ``mV``, or an empty string without a unit."""
    default_symbol_overrides = {ureg.standard_gravity: "g"}

    if unit is None:
        return ""
    symbols = {**default_symbol_overrides, **(custom_unit_symbols or {})}
    return symbols.get(unit, f"{unit:~P}")


def validate_label_set(label_set: LabelSetView) -> None:
    """Make sure that each label fits on one line, as the options and the reply write it.

    Raises:
        TimeFValidationError: If a label holds a line break, which would read as two labels.
    """
    for label in label_set.labels:
        if "\n" in label.name:
            raise TimeFValidationError(
                f"label {label.name!r} holds a line break, but the prompt writes each label on one line"
            )


def shuffle_label_set(label_set: LabelSetView, rng: random.Random) -> LabelSetView:
    """Return the label set with its labels shuffled with ``rng``, such as ``ctx.rng("options")``."""
    labels = list(label_set.labels)
    rng.shuffle(labels)
    return dataclasses.replace(label_set, labels=tuple(labels))


def describe_span(span: TimePointView | TimeIntervalView) -> str:
    """Write a span in seconds since the Record's origin, such as ``1-2 s`` or ``at 5 s``."""
    if isinstance(span, TimePointView):
        return f"at {render_seconds(span.at_us)} s"
    return f"{render_seconds(span.start_us)}-{render_seconds(span.end_us)} s"


def describe_annotation(item: AnnotationView) -> str:
    """Write an annotation with its description and span after the key.

    Examples: ``spike (1-2 s): big``, ``stimulus (at 5 s)``, and ``placement (Where it was worn.):`` with the value on
    the next line. A description moves the value to the next line, as a text list's items already are.

    Returns:
        The annotation as text.
    """
    head = item.key
    if item.description:
        head += f" ({item.description})"
    if item.span is not None:
        head += f" ({describe_span(item.span)})"
    # render_annotation_line starts with the key: nothing more for a marker, ": value", or ":" and a text list.
    rest = render_annotation_line(item).removeprefix(item.key)
    if item.description and rest.startswith(": "):
        rest = ":\n" + rest.removeprefix(": ")
    return head + rest


def scalar_question(task: TaskInputView) -> PromptBuilder:
    """The requested quantity and unit are shown even for tasks without a question."""
    prompt = PromptBuilder()
    if isinstance(task, ScalarInputView):
        symbol = render_unit_symbol(task.unit)
        if task.target_name or symbol:
            prompt.add_text(f"Predict {task.target_name or 'the value'}" + (f" ({symbol})" if symbol else "") + ".")
    return prompt


def _location(item: LocationView) -> str:
    prefix = ", ".join(item.channels) + ": " if item.channels else ""
    if item.frame == "steps":
        return prefix + (f"step {item.start}" if item.end is None else f"steps [{item.start}, {item.end})")
    start = render_seconds(item.start)
    return prefix + (f"{start} s" if item.end is None else f"[{start}, {render_seconds(item.end)}) s")


def _plain_record(_number: int, record: RecordView) -> PromptBuilder:
    prompt = PromptBuilder()
    for signal in record.signals:
        prompt.add_signal(signal)
    return prompt


def _plain_signal(signal: SignalView) -> PromptBuilder:
    return PromptBuilder().add_signal(signal)


def target_prompt(
    task: TaskTargetView,
    record_prompt: Callable[[int, RecordView], PromptBuilder] = _plain_record,
    signal_prompt: Callable[[SignalView], PromptBuilder] = _plain_signal,
) -> PromptBuilder:
    """The rationale is followed by the reply items in their original order."""
    prompt = PromptBuilder()
    if isinstance(task.input_view, ClassificationInputView):
        validate_label_set(task.input_view.label_set)
    if task.rationale is not None:
        prompt.add_text(task.rationale, "")
    for number, item in enumerate(task.items, start=1):
        if isinstance(item, RecordView):
            prompt += record_prompt(number, item)
        elif isinstance(item, SignalView):
            prompt += signal_prompt(item)
        elif isinstance(item, AnnotationView):
            prompt.add_text(describe_annotation(item))
        elif isinstance(item, CandidateMatch):
            prompt.add_text(f"Candidate {item.number}" + (f", channel {item.channel}" if item.channel else ""))
        elif isinstance(item, LocationView):
            prompt.add_text(_location(item))
        else:
            prompt.add_text(str(item))
    return prompt
