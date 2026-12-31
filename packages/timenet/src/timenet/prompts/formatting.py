"""Text helpers that the default prompt renderers share."""

from collections.abc import Callable, Iterable, Mapping
import dataclasses
from decimal import Decimal
from itertools import count
import random
from typing import assert_never

import pint

from timenet.errors import TimeFValidationError
from timenet.prompts.render import PromptBuilder
from timenet.prompts.views import (
    AnnotationView,
    CandidateMatch,
    ClassificationInputView,
    LabelSetView,
    RecordView,
    ScalarPredictionInputView,
    SignalView,
    SpanTargetView,
    SpanView,
    StepPointView,
    TaskInputView,
    TaskTargetView,
    TemporalLocalizationInputView,
    TimeIntervalView,
    TimePointView,
)
from timenet.types import ureg


NO_EVENTS = "No events"
"""The reply to a localization task whose inputs hold no event."""

NO_LABEL_REPLY = "None"
"""The reply to a multi-label task when no label applies."""

_NONE_LABELS = frozenset({"none", "none of the above"})
"""Label names, in lower case, that say that no other label applies. Extend it when a dataset uses another one."""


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


def has_none_label(label_set: LabelSetView) -> bool:
    """Return whether the set has a label for "no other label applies", such as ``None``, in upper or lower case."""
    return any(label.name.casefold() in _NONE_LABELS for label in label_set.labels)


def add_no_label_instruction(answer_instruction: str, label_set: LabelSetView) -> str:
    """Add how to answer a multi-label task when no option applies.

    Returns:
        The instruction with one more sentence. A set with its own label for this, such as ``None``, leaves
        it as it is, because the options already show how to say that nothing applies.
    """
    if has_none_label(label_set):
        return answer_instruction
    return f'{answer_instruction} If no option applies, answer "{NO_LABEL_REPLY}".'


def shuffle_label_set(label_set: LabelSetView, rng: random.Random) -> LabelSetView:
    """Return the label set with its labels shuffled with ``rng``, such as ``ctx.rng("options")``."""
    labels = list(label_set.labels)
    rng.shuffle(labels)
    return dataclasses.replace(label_set, labels=tuple(labels))


def describe_span(span: SpanView) -> str:
    """Spans are written in seconds from the record origin or in sample steps.

    Points are shown as ``at 5 s`` or ``at step 5``. Range ends are excluded.

    Returns:
        Text such as ``1-2 s`` or ``steps 0-12``.
    """
    if isinstance(span, TimePointView):
        return f"at {render_seconds(span.at_us)} s"
    if isinstance(span, TimeIntervalView):
        return f"{render_seconds(span.start_us)}-{render_seconds(span.end_us)} s"
    if isinstance(span, StepPointView):
        return f"at step {span.at}"
    return f"steps {span.start}-{span.stop}"


def describe_annotation(item: AnnotationView) -> str:
    """Annotation descriptions and spans are shown after their keys.

    If a description is present, the value is placed on the next line.

    Returns:
        Text such as ``spike (1-2 s): big``.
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


def scalar_question(task: ScalarPredictionInputView) -> PromptBuilder:
    """Scalar questions are built from the requested quantity and unit.

    Returns:
        A builder with text such as ``Predict speed (m/s).``. If both fields
        are absent, an empty builder is returned.
    """
    prompt = PromptBuilder()
    symbol = render_unit_symbol(task.unit)
    if task.target_name or symbol:
        prompt.add_text(f"Predict {task.target_name or 'the value'}" + (f" ({symbol})" if symbol else "") + ".")
    return prompt


def describe_candidate(number: int, channel: str | None = None) -> str:
    """Name a candidate, or one of its Signals, in the same words in the input and in the reply.

    Returns:
        Text such as ``Candidate 2`` or ``Candidate 2, channel x``.
    """
    return f"Candidate {number}" + (f", channel {channel}" if channel else "")


def has_several_channels(task: TaskInputView) -> bool:
    """Return whether the input Records hold more than one Signal, so that a reply has to name the ones it means."""
    return sum(len(record.signals) for record in task.input_records) > 1


def _span_target(item: SpanTargetView, *, name_channels: bool) -> str:
    prefix = ", ".join(item.channels) + ": " if name_channels and item.channels else ""
    return prefix + describe_span(item.span)


def _plain_record(_number: int, record: RecordView) -> PromptBuilder:
    prompt = PromptBuilder()
    for signal in record.signals:
        prompt.add_signal(signal)
    return prompt


def _plain_signal(signal: SignalView) -> PromptBuilder:
    return PromptBuilder().add_signal(signal)


def _empty_target_prompt(task: TaskInputView) -> PromptBuilder:
    prompt = PromptBuilder()
    if isinstance(task, TemporalLocalizationInputView):
        prompt.add_text(NO_EVENTS)
    if isinstance(task, ClassificationInputView) and not has_none_label(task.label_set):
        prompt.add_text(NO_LABEL_REPLY)
    return prompt


def target_prompt(
    task: TaskTargetView,
    record_prompt: Callable[[int, RecordView], PromptBuilder] = _plain_record,
    signal_prompt: Callable[[SignalView], PromptBuilder] = _plain_signal,
) -> PromptBuilder:
    """Reply items are rendered in task order after any rationale.

    The reply to a localization task without a target is ``No events``, and to a classification task without a
    target it is ``None``. The latter reply is empty if the label set has its own label for this, because the task
    must then have that label as its target. Spans on some of the channels start with the names of these channels,
    unless the input has only one channel.

    Returns:
        A builder with the rationale, if any, and the reply.
    """
    prompt = PromptBuilder()
    if isinstance(task.input_view, ClassificationInputView):
        validate_label_set(task.input_view.label_set)
    if task.rationale is not None:
        prompt.add_text(task.rationale, "")
    if not task.targets:
        prompt += _empty_target_prompt(task.input_view)
    record_numbers = count(1)
    for item in task.targets:
        if isinstance(item, RecordView):
            prompt += record_prompt(next(record_numbers), item)
        elif isinstance(item, SignalView):
            prompt += signal_prompt(item)
        elif isinstance(item, AnnotationView):
            prompt.add_text(describe_annotation(item))
        elif isinstance(item, CandidateMatch):
            prompt.add_text(describe_candidate(item.number, item.channel))
        elif isinstance(item, SpanTargetView):
            prompt.add_text(_span_target(item, name_channels=has_several_channels(task.input_view)))
        elif isinstance(item, str):
            prompt.add_text(item)
        elif isinstance(item, bool | int | float):
            prompt.add_text(str(item))
        else:
            assert_never(item)
    return prompt
