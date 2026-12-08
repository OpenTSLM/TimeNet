"""Text helpers that the default prompt renderers share."""

from collections.abc import Iterable, Mapping
import dataclasses
from decimal import Decimal
import random

import pint

from timenet.errors import TimeFValidationError
from timenet.prompts.render import PromptBuilder
from timenet.prompts.views import AnnotationView, ClassificationInputView, LabelSetView, TaskTargetView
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


def target_prompt(task: TaskTargetView) -> PromptBuilder:
    """Build the expected reply: the rationale and an empty line, then one label or answer per line."""
    prompt = PromptBuilder()
    if isinstance(task.input_view, ClassificationInputView):
        validate_label_set(task.input_view.label_set)
    if task.rationale is not None:
        prompt.add_text(task.rationale, "")
    return prompt.add_text(*task.targets)
