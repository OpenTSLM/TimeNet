from _prompt_capture import Capture
from pydantic import ValidationError
import pytest
from typing_extensions import override

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import (
    PromptBuilder,
    PromptRenderer,
    RenderContext,
    RenderedPrompt,
    SignalPart,
    SignalTextFormatter,
    TextPart,
    render,
)
from timenet.prompts.views import TaskInputView, TaskTargetView, build_view
from timenet.types import ClassificationTask, MissingReason, MissingValues, TimeSeriesSpec, ureg


class _Question(PromptRenderer):
    """Asks a question without Signals and replies with the labels."""

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        return PromptBuilder().add_text("Question?")

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        return PromptBuilder().add_text(*task.text_targets_or_raise())


class _Style(PromptRenderer):
    """Draws a style from the same stream for the input and for the reply."""

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        return PromptBuilder().add_text(ctx.rng("style").choice("ABCDEFGH"))

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        return PromptBuilder().add_text(ctx.rng("style").choice("ABCDEFGH"))


def test_builder_lays_out_text_and_signal_parts(capture: Capture):
    x, y, _ = build_view(capture.task).input_view.input_records[0].signals

    parts = (
        PromptBuilder()
        .add_text("one", "two")
        .add_text("")
        .add_signal(x, caption="lead: II")
        .add_signal(y)
        .add_text("  three")
        .build()
    )

    assert parts == (
        TextPart("one\ntwo\n"),
        SignalPart(x.scoped_signal, "lead: II"),
        SignalPart(y.scoped_signal, None),
        TextPart("  three"),
    )


def test_builder_adds_another_builder_in_place(capture: Capture):
    [x, *_] = build_view(capture.task).input_view.input_records[0].signals
    prompt = PromptBuilder().add_text("one")
    builder = prompt

    prompt += PromptBuilder().add_text("two").add_signal(x)

    assert prompt is builder
    assert prompt.build() == (TextPart("one\ntwo"), SignalPart(x.scoped_signal))


def test_render_builds_the_input_and_the_reply(capture: Capture):
    assert render(capture.task, _Question()) == RenderedPrompt(
        input=(TextPart("Question?"),), target=(TextPart("sleep"),)
    )


def test_render_passes_one_context_with_the_seed_and_the_task_id(capture: Capture):
    seen: list[RenderContext] = []

    class Spy(_Question):
        @override
        def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
            seen.append(ctx)
            return super().render_input_prompt(task, ctx)

        @override
        def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
            seen.append(ctx)
            return super().render_target_prompt(task, ctx)

    render(capture.task, Spy(), random_seed=5)

    assert seen[0] is seen[1]
    assert (seen[0].random_seed, seen[0]._task_id) == (5, str(capture.task.id))


def test_input_and_target_agree_on_a_drawn_choice(capture: Capture):
    for seed in range(10):
        prompt = render(capture.task, _Style(), random_seed=seed)
        assert prompt.input == prompt.target


def test_one_seed_gives_each_task_its_own_draws(capture: Capture):
    other = capture.replace()

    def styles(task: ClassificationTask) -> list[tuple]:
        return [render(task, _Style(), random_seed=seed).input for seed in range(10)]

    assert styles(capture.task) == styles(capture.task)
    assert styles(capture.task) != styles(other)


def test_signals_as_text_write_the_values_into_the_text(capture: Capture):
    spec = TimeSeriesSpec(
        spec_type="x",
        name="X",
        unit_value=ureg.dimensionless,
        dtype="float64",
        missing=MissingValues(reason=MissingReason.SENSOR_GAP),
    )
    signal = Signal(spec=spec, time_axis=OrdinalAxis(), name="x", data=[1.0, 0.5, -0.0, None, 2.123456])
    task = capture.add(
        ClassificationTask(
            inputs=[Record(sources=[Source("s", signals=[signal])])], targets="sleep", label_set=capture.label_set()
        )
    )

    class Captioned(_Question):
        @override
        def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
            [signal] = task.input_records[0].signals
            return PromptBuilder().add_text("Signal:").add_signal(signal, caption="lead: II").add_text("Question?")

    parts = render(task, Captioned(), signal_formatter=SignalTextFormatter(significant_digits=3)).input

    assert parts == (TextPart("Signal:\nlead: II\n[1.0, 0.5, -0.0, null, 2.12]\nQuestion?"),)


def float_signal(values: list[float]) -> Signal:
    spec = TimeSeriesSpec(spec_type="x", name="X", unit_value=ureg.dimensionless, dtype="float64")
    return Signal(spec=spec, time_axis=OrdinalAxis(), name="x", data=values)


def test_formatter_rounds_to_significant_digits_and_writes_floats_like_repr():
    values = [123456.7, 10.0, 0.0001234, 0.000012345, -2.5e16]

    assert (
        SignalTextFormatter(significant_digits=2).format(SignalPart(float_signal(values)))
        == "[120000.0, 10.0, 0.00012, 1.2e-05, -2.5e+16]"
    )


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")], ids=["nan", "inf", "-inf"])
def test_formatter_rejects_values_that_are_not_finite(value: float):
    with pytest.raises(TimeFValidationError, match="NaN or infinity"):
        SignalTextFormatter().format(SignalPart(float_signal([1.0, value])))


def test_signal_text_formatter_needs_a_significant_digit():
    with pytest.raises(ValidationError, match="significant_digits"):
        SignalTextFormatter(significant_digits=0)


def test_renderer_repr_names_the_class_without_an_address():
    assert repr(_Question()) == "_Question()"
