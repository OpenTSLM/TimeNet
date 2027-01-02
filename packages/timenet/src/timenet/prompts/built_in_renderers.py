"""Store the settings of a built-in renderer as data, and build the renderer from them again."""

from collections.abc import Mapping
from typing import Annotated, Any, TypeAlias

from pydantic import Field, TypeAdapter, ValidationError

from timenet.errors import TimeFValidationError
from timenet.prompts.basic_renderer import BasicPromptRenderer
from timenet.prompts.verbose_renderer import VerbosePromptRenderer
from timenet.types._model import _first_problem


BuiltInPromptRenderer: TypeAlias = Annotated[BasicPromptRenderer | VerbosePromptRenderer, Field(discriminator="type")]
"""A renderer of TimeNet, as a pydantic field: its ``type`` names the renderer, and the other keys are its settings."""

_BUILT_IN_PROMPT_RENDERER: TypeAdapter[BasicPromptRenderer | VerbosePromptRenderer] = TypeAdapter(BuiltInPromptRenderer)


def build_prompt_renderer(settings: Mapping[str, Any]) -> BasicPromptRenderer | VerbosePromptRenderer:
    """Build a renderer of TimeNet from its settings, as ``renderer.model_dump(mode="json")`` gives them.

    ``type`` names the renderer, such as ``basic`` or ``verbose``, and the other keys are its settings. Nested
    settings, such as the ``options`` of the verbose renderer, are mappings. The settings name no code, so they
    can come from a file that someone else wrote.

    Returns:
        The renderer.

    Raises:
        TimeFValidationError: If ``type`` names no renderer of TimeNet, or a setting is unknown or has the wrong
            type.
    """
    try:
        return _BUILT_IN_PROMPT_RENDERER.validate_python(settings)
    except ValidationError as error:
        raise TimeFValidationError(f"prompt renderer settings: {_first_problem(error)}") from error
