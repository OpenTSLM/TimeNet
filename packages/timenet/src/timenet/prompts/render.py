"""Render a task with a prompt renderer into model-neutral parts.

A renderer is a subclass of :class:`PromptRenderer`. Its methods get a view of the task,
and return a :class:`PromptBuilder` with text and Signals.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
import json
import random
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
        """Add lines of text to the prompt.

        Returns:
            The builder, so that calls can be chained.

        Raises:
            TimeFValidationError: If a line is not text, such as a target of another kind.
        """
        for line in lines:
            if not isinstance(line, str):
                raise TimeFValidationError(f"add_text() takes text, got {type(line).__name__}")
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


@dataclass(frozen=True, slots=True)
class RenderContext:
    """What belongs to one rendering, not to the task, such as a random seed.

    :func:`render` passes the same context to the input call and the target call, so a choice that both make from
    the same stream comes out the same. The context holds no state, so it can be shared freely.
    """

    random_seed: int | str = 0
    """The seed of this rendering. A renderer that does not vary ignores it.

    A str lets you combine parts, such as ``f"{dataset_id}:{epoch}"``.
    """
    _task_id: str | None = field(default=None, init=False, repr=False)
    """The ID of the task being rendered. Only :meth:`_for_task` sets it. Not for renderers."""

    def __post_init__(self) -> None:
        if not isinstance(self.random_seed, int | str):
            raise TimeFValidationError(
                f"the random seed must be an int or a str, not {type(self.random_seed).__name__}; "
                "convert a NumPy integer with int()"
            )

    @classmethod
    def _for_task(cls, random_seed: int | str, task_id: str) -> "RenderContext":
        """Return the context that :func:`render` passes to both renderer calls for one task."""
        ctx = cls(random_seed=random_seed)
        # ruff: ignore[unnecessary-dunder-call] - the context is frozen, and the constructor does not take the ID
        object.__setattr__(ctx, "_task_id", task_id)
        return ctx

    def rng(self, stream: str) -> random.Random:
        """Return a new random number generator for this rendering, task and stream.

        The same seed, task and stream always give the same draws, in any process and on any machine with the same
        Python version. Each call starts again from the same point, so call it once per stream and keep the result.

        Args:
            stream: What the draws decide, such as ``"options"``. Each stream draws independently of the others.

        Returns:
            A generator of its own, which no other call shares.

        Raises:
            TimeFValidationError: If the context has no task ID, because it was not the one that :func:`render`
                passes. A context that is built, or copied with ``dataclasses.replace()``, has none.
        """
        if self._task_id is None:
            raise TimeFValidationError(
                f"stream {stream!r}: the context has no task ID; draw only from the context that render() passes"
            )
        # JSON keeps the parts apart: seed "1:2" with stream "x" differs from seed "1" with stream "2:x".
        # ruff: ignore[suspicious-non-cryptographic-random-usage] - choices for prompts, not a secret
        return random.Random(json.dumps([self.random_seed, self._task_id, stream]))


class PromptRenderer(ABC):
    """A prompt renderer. A subclass builds the prompt of each section.

    To know which text a model saw, log ``repr(renderer)`` with the installed TimeNet version. A
    subclass with settings overrides ``__repr__`` to show them.
    """

    def __repr__(self) -> str:
        return f"{type(self).__name__}()"

    @abstractmethod
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Build what the model receives. The input view has no targets and no rationale."""

    @abstractmethod
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Build the expected reply."""


def render(
    task: Task,
    renderer: PromptRenderer,
    *,
    random_seed: int | str = 0,
    signal_formatter: SignalTextFormatter | None = None,
) -> RenderedPrompt:
    """Render the input and the expected reply. For inference, use only the ``input`` parts.

    Args:
        task: A task in a dataset.
        renderer: The renderer.
        random_seed: The seed of a renderer that varies its text, such as one that shuffles the options. The
            seed and the task's ID fix every draw, so one seed for a whole run or epoch gives each task its own
            variant. Pass another seed, such as the next epoch, to get other variants. A str lets you combine
            parts, such as ``f"{dataset_id}:{epoch}"``.
        signal_formatter: How to write each Signal into the text. Without it, each Signal is a part of its own.

    Returns:
        The input parts and the target parts.

    Raises:
        TimeFValidationError: If the task is of another type, is not in a dataset, does not fit the renderer,
            or breaks a rule of the views.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by the helpers
    built = build_view(task)
    ctx = RenderContext._for_task(random_seed, str(task.id))
    input_parts = renderer.render_input_prompt(built.input_view, ctx).build(signal_formatter)
    target_parts = renderer.render_target_prompt(built.target_view, ctx).build(signal_formatter)
    return RenderedPrompt(input=input_parts, target=target_parts)
