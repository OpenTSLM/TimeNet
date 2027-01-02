from _prompt_capture import Capture
import pytest

from timenet.prompts import RenderContext
from timenet.prompts.formatting import render_seconds, render_unit_symbol, shuffle_label_set
from timenet.prompts.views import ClassificationInputView, build_view
from timenet.types import ureg


@pytest.mark.parametrize(
    ("unit", "symbol"),
    [(None, ""), ("dimensionless", ""), ("standard_gravity", "g"), ("millivolt", "mV"), ("degree_Celsius", "°C")],
)
def test_unit_symbol(unit, symbol):
    assert render_unit_symbol(None if unit is None else ureg.Unit(unit)) == symbol


def test_custom_unit_symbols_take_precedence():
    custom = {ureg.standard_gravity: "G", ureg.Unit("mV"): ""}

    assert render_unit_symbol(ureg.standard_gravity, custom) == "G"
    assert render_unit_symbol(ureg.Unit("millivolt"), custom) == ""
    assert render_unit_symbol(ureg.hertz, custom) == "Hz"


def test_shuffle_label_set_shuffles_only_the_labels(capture: Capture):
    view = build_view(capture.task).input_view
    assert isinstance(view, ClassificationInputView)

    shuffled = shuffle_label_set(view.label_set, RenderContext._for_task(7, "12").rng("options"))

    assert [label.name for label in view.label_set.labels] == ["light", "moderate-vigorous", "sedentary", "sleep"]
    # Pinned, so that a change of the shuffle between Python versions fails here.
    assert [label.name for label in shuffled.labels] == ["sedentary", "moderate-vigorous", "sleep", "light"]
    assert (shuffled.name, shuffled.description, shuffled.multi_label) == (
        view.label_set.name,
        view.label_set.description,
        view.label_set.multi_label,
    )


@pytest.mark.parametrize(
    ("microseconds", "text"),
    [
        (1_234_567_000_000, "1234567"),
        (12_345_678_000, "12345.678"),
        (1_500_000, "1.5"),
        (1, "0.000001"),
        (0, "0"),
        (-2_500_000, "-2.5"),
    ],
)
def test_render_seconds_is_exact(microseconds, text):
    assert render_seconds(microseconds) == text
