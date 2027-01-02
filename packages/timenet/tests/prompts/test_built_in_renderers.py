from pydantic import ValidationError
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import BasicPromptRenderer, OptionSettings, VerbosePromptRenderer, build_prompt_renderer


@pytest.mark.parametrize(
    ("build", "setting"),
    [
        pytest.param(
            lambda: BasicPromptRenderer(shuffle_options="False"),  # ty: ignore[invalid-argument-type]
            "shuffle_options",
            id="basic",
        ),
        pytest.param(
            lambda: OptionSettings(shuffle="False"),  # ty: ignore[invalid-argument-type]
            "shuffle",
            id="options",
        ),
        pytest.param(
            lambda: VerbosePromptRenderer(options={"shuffle": "False"}),
            "options.shuffle",
            id="verbose",
        ),
    ],
)
def test_a_setting_of_the_wrong_type_fails_when_the_renderer_is_built(build, setting: str):
    with pytest.raises(ValidationError, match=rf"{setting}\n +Input should be a valid boolean"):
        build()


@pytest.mark.parametrize(
    ("settings", "problem"),
    [
        pytest.param(
            {"type": "basic", "shuffle_options": "False"},
            "basic.shuffle_options: Input should be a valid boolean",
            id="wrong type",
        ),
        pytest.param({"type": "short"}, "does not match any of the expected tags: 'basic', 'verbose'", id="type"),
        pytest.param({"_target_": "timenet.prompts.BasicPromptRenderer"}, "Unable to extract tag", id="hydra form"),
        pytest.param({"type": "basic", "colour": "red"}, "basic.colour: Extra inputs are not permitted", id="setting"),
    ],
)
def test_settings_that_build_no_renderer_of_timenet_fail(settings: dict[str, str], problem: str):
    with pytest.raises(TimeFValidationError, match=problem):
        build_prompt_renderer(settings)
