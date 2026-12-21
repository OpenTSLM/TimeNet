"""Render TimeNet tasks into model-neutral prompts.

A renderer subclasses :class:`PromptRenderer` and builds the prompt of the input and of the expected reply.
:func:`render` renders both into parts that a model turns into its own format. For inference, a model uses only
the parts of the input.
"""

from timenet.prompts.basic_renderer import BasicPromptRenderer
from timenet.prompts.built_in_renderers import BuiltInPromptRenderer, build_prompt_renderer
from timenet.prompts.option_settings import (
    OptionBullet,
    OptionMarker,
    OptionMarkerSeparator,
    OptionReplyFormat,
    OptionSettings,
)
from timenet.prompts.render import (
    PromptBuilder,
    PromptPart,
    PromptRenderer,
    RenderContext,
    RenderedPrompt,
    SignalPart,
    SignalTextFormatter,
    TextPart,
    render,
)
from timenet.prompts.verbose_renderer import VerbosePromptRenderer


__all__ = [
    "BasicPromptRenderer",
    "BuiltInPromptRenderer",
    "OptionBullet",
    "OptionMarker",
    "OptionMarkerSeparator",
    "OptionReplyFormat",
    "OptionSettings",
    "PromptBuilder",
    "PromptPart",
    "PromptRenderer",
    "RenderContext",
    "RenderedPrompt",
    "SignalPart",
    "SignalTextFormatter",
    "TextPart",
    "VerbosePromptRenderer",
    "build_prompt_renderer",
    "render",
]
