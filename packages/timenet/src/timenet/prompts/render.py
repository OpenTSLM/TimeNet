"""Render a task with a prompt renderer into model-neutral parts.

A renderer is a subclass of :class:`PromptRenderer`. Its methods get a view of the task,
and return a :class:`PromptBuilder` with text and Signals.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
import json
from typing import Self, TypeAlias

import pyarrow as pa
import pyarrow.compute as pc
from pydantic import Field

from timenet.dataset import Signal
from timenet.errors import TimeFValidationError
from timenet.prompts.views import SignalView, TaskInputView, TaskTargetView, build_view
from timenet.types import Task
from timenet.types._model import TimeFModel


@dataclass(frozen=True)
class TextPart:
    """Text for the model."""

    text: str


@dataclass(frozen=True)
class SignalPart:
    """One Signal's scoped data: a stripped copy of the Signal, with an optional caption."""

    signal: Signal
    caption: str | None = None
    """Text that belongs to the Signal, such as its selected annotations, or ``None``."""


PromptPart: TypeAlias = TextPart | SignalPart


@dataclass(frozen=True)
class RenderedPrompt:
    """The parts of the input and of the expected reply."""

    input: tuple[PromptPart, ...]
    """The parts of the input."""
    target: tuple[PromptPart, ...]


class SignalTextFormatter(TimeFModel):
    """Write each Signal part into the text, for a model that reads numbers as text.

    The caption comes first, on its own line, then the values as a list. A float is rounded to ``significant_digits``
    significant digits and written as ``repr()`` writes it, such as ``0.3827``, ``1.0`` or ``1.2e-05``. A missing
    value is ``null``. NaN and infinity fail: mark such a value as missing instead.
    """

    significant_digits: int = Field(default=4, ge=1)

    def format(self, part: SignalPart) -> str:
        """Return the part as text: its caption, if any, then its values as a list, such as ``[0.4973, 0.0, null]``.

        Raises:
            TimeFValidationError: If a value is NaN or infinite.
        """
        values = part.signal.to_arrow()
        if not _all_finite(values):
            raise TimeFValidationError(
                f"Signal {part.signal.name!r} holds NaN or infinity; mark such a value as missing instead"
            )
        text = json.dumps(self._round(values.to_pylist()))
        return text if part.caption is None else f"{part.caption}\n{text}"

    def _round(self, value: object) -> object:
        """Round each float, also in nested lists, to the significant digits."""
        if isinstance(value, list):
            return [self._round(item) for item in value]
        if isinstance(value, float):
            return float(f"{value:.{self.significant_digits}g}")
        return value


def _all_finite(values: pa.Array) -> bool:
    """Return whether no float value is NaN or infinite. Missing values count as finite."""
    if isinstance(values, pa.ExtensionArray):
        values = values.storage
    while (
        pa.types.is_list(values.type) or pa.types.is_fixed_size_list(values.type) or pa.types.is_large_list(values.type)
    ):
        values = values.flatten()
    if not pa.types.is_floating(values.type):
        return True
    return pc.all(pc.is_finite(values)).as_py() is not False  # ty: ignore[unresolved-attribute]


class PromptBuilder:
    """Collect the lines of text and the Signals of one prompt, in order.

    A renderer adds Signals via their SignalView and the builder later decides how to handle them.
    The lines of text between two Signals become one text part, joined with line breaks and kept as written.
    """

    def __init__(self) -> None:
        self._items: list[str | SignalPart] = []

    def __iadd__(self, other: "PromptBuilder") -> Self:
        self._items.extend(other._items)
        return self

    def add_text(self, *lines: str) -> Self:
        """Add lines of text to the prompt."""
        self._items.extend(lines)
        return self

    def add_signal(self, signal: SignalView, caption: str | None = None) -> Self:
        """Add a signal with an optional caption to the prompt.

        Args:
            signal: A Signal of the view that the renderer got.
            caption: Text that belongs to this Signal, such as its selected annotations. The
                part keeps the two together. ``None`` adds no caption.

        Returns:
            The builder, so that calls can be chained.
        """
        self._items.append(SignalPart(signal.scoped_signal, caption))
        return self

    def build(self, signal_formatter: SignalTextFormatter | None = None) -> tuple[PromptPart, ...]:
        """Return the parts. :func:`render` calls this.

        Args:
            signal_formatter: How to write each Signal into the text. Without it, each Signal is a part of its own.

        Returns:
            The parts, in the order that the renderer added them.
        """
        parts: list[PromptPart] = []
        lines: list[str] = []

        def end_text_part() -> None:
            if lines:
                parts.append(TextPart("\n".join(lines)))
            lines.clear()

        for item in self._items:
            if isinstance(item, str):
                lines.append(item)
                continue
            if signal_formatter is not None:
                lines.append(signal_formatter.format(item))
                continue
            end_text_part()
            parts.append(item)
        end_text_part()
        return tuple(parts)


class PromptRenderer(ABC):
    """A prompt renderer. A subclass builds the prompt of each section.

    To know which text a model saw, log ``repr(renderer)`` with the installed TimeNet version. A
    subclass with settings overrides ``__repr__`` to show them.
    """

    def __repr__(self) -> str:
        return f"{type(self).__name__}()"

    @abstractmethod
    def render_input_prompt(self, task: TaskInputView) -> PromptBuilder:
        """Build what the model receives. The input view has no targets and no rationale."""

    @abstractmethod
    def render_target_prompt(self, task: TaskTargetView) -> PromptBuilder:
        """Build the expected reply."""


def render(
    task: Task,
    renderer: PromptRenderer,
    *,
    signal_formatter: SignalTextFormatter | None = None,
    shuffle_seed: int | None = None,
) -> RenderedPrompt:
    """Render the input and the expected reply. For inference, use only the ``input`` parts.

    Args:
        task: A classification task or an answer task.
        renderer: The renderer.
        signal_formatter: How to write each Signal into the text. Without it, each Signal is a part of its own.
        shuffle_seed: Shuffle the options, in an order that the seed and the task's ID fix. ``None`` keeps the
            label set's order. The task must be in a dataset, so that it has an ID.

    Returns:
        The input parts and the target parts.

    Raises:
        TimeFValidationError: If the task is of another type, is not in a dataset, does not fit the renderer,
            or breaks a rule of the views.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by the helpers
    view = build_view(task, shuffle_seed)
    input_parts = renderer.render_input_prompt(view.input_view).build(signal_formatter)
    target_parts = renderer.render_target_prompt(view.target_view).build(signal_formatter)
    return RenderedPrompt(input=input_parts, target=target_parts)
