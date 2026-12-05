"""Render TimeNet tasks into model-neutral prompts.

A renderer subclasses :class:`PromptRenderer` and builds the prompt of the input and of the expected reply.
:func:`render` renders both into parts that a model turns into its own format. For inference, a model uses only
the parts of the input.
"""

from timenet.prompts.basic_renderer import BasicPromptRenderer
from timenet.prompts.render import (
    PromptBuilder,
    PromptPart,
    PromptRenderer,
    RenderedPrompt,
    SignalPart,
    SignalTextFormatter,
    TextPart,
    render,
)
from timenet.prompts.snapshot import SNAPSHOT_RENDERERS, PlotFormat, assert_prompt_snapshot, write_prompt_snapshot


__all__ = [
    "SNAPSHOT_RENDERERS",
    "BasicPromptRenderer",
    "PlotFormat",
    "PromptBuilder",
    "PromptPart",
    "PromptRenderer",
    "RenderedPrompt",
    "SignalPart",
    "SignalTextFormatter",
    "TextPart",
    "assert_prompt_snapshot",
    "render",
    "write_prompt_snapshot",
]
