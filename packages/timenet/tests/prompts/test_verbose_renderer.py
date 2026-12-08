import dataclasses
from fractions import Fraction

from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis, RegularAxis, TimeAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import TextPart, VerbosePromptRenderer, render
from timenet.types import (
    Annotation,
    ClassificationTask,
    Label,
    LabelSet,
    StepInterval,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
)


_QUESTION = "What is the subject doing?"
_LABEL_SET = "Label set: walmsley_2020: Movement behavior."


def _text(parts) -> str:
    return "\n".join(part.text for part in parts if isinstance(part, TextPart))


_OPTIONS = (
    "\nOptions:"
    "\n  - light: Waking behavior below 3 METs that is not sedentary behavior."
    "\n  - moderate-vigorous: All behavior at 3 METs or more."
    "\n  - sedentary: Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture."
    "\n  - sleep: Non-waking behavior."
)


@pytest.mark.parametrize(
    ("settings", "after_the_label_set"),
    [
        pytest.param({}, f"{_OPTIONS}\nAnswer with one label.", id="options and instruction"),
        pytest.param({"render_options": False}, "\nAnswer with one label.", id="instruction only"),
        pytest.param({"render_options": False, "render_answer_instructions": False}, "", id="neither"),
    ],
)
def test_a_task_prompt_replaces_the_question(capture: Capture, settings, after_the_label_set):
    text = _text(render(capture.replace(prompt=_QUESTION), VerbosePromptRenderer(**settings)).input)

    assert text.endswith(f"instructions: Use only the acceleration.\n{_QUESTION}\n{_LABEL_SET}{after_the_label_set}")
    assert "Which label matches" not in text


def test_metadata_and_the_target_stay_out_of_the_prompt(capture: Capture):
    text = _text(render(capture.task, VerbosePromptRenderer()).input)

    for hidden in ("P001", "sleeping", "12345"):
        assert hidden not in text


def test_indents_the_items_of_a_text_list(capture: Capture):
    steps = capture.record.annotate(Annotation("steps", value=["sit down", "stand up"]))

    text = _text(render(capture.replace(input_annotations=[steps]), VerbosePromptRenderer()).input)

    assert "Record 1:\n  steps:\n    1. sit down\n    2. stand up\n  Source:" in text


def test_writes_the_span_of_each_annotation(capture: Capture):
    spike = capture.x.annotate(Annotation("spike", value="big", span=TimeInterval.seconds(11, 12)))
    stimulus = capture.x.annotate(Annotation("stimulus", span=TimePoint.seconds(15)))
    steps = capture.record.annotate(
        Annotation("steps", value=["sit down", "stand up"], span=TimeInterval.seconds(10, 20))
    )
    task = capture.replace(input_annotations=[spike, stimulus, steps])

    text = _text(render(task, VerbosePromptRenderer()).input)

    assert "Record 1:\n  steps (10-20 s):\n    1. sit down\n    2. stand up\n" in text
    assert "      spike (11-12 s): big\n      stimulus (at 15 s)" in text


def test_the_span_of_a_text_with_a_line_break_follows_the_key(capture: Capture):
    note = capture.x.annotate(Annotation("note", value="line one:\nline two", span=TimeInterval.seconds(11, 12)))

    text = _text(render(capture.replace(input_annotations=[note]), VerbosePromptRenderer()).input)

    assert "      note (11-12 s): line one:\n        line two\n" in text


def test_a_description_follows_the_key_and_moves_the_value_to_the_next_line(capture: Capture):
    placement = capture.x.annotate(Annotation("placement", value="dominant wrist", description="Where it was worn."))
    spike = capture.x.annotate(
        Annotation("spike", value="big", description="A sharp peak.", span=TimeInterval.seconds(11, 12))
    )
    events = capture.x.annotate(
        Annotation("events", value=["step", "turn"], description="Steps taken.", span=TimeInterval.seconds(10, 20))
    )
    stimulus = capture.x.annotate(Annotation("stimulus", description="A light flash.", span=TimePoint.seconds(15)))
    task = capture.replace(input_annotations=[placement, spike, events, stimulus])

    text = _text(render(task, VerbosePromptRenderer()).input)

    assert (
        "      placement (Where it was worn.):\n        dominant wrist\n"
        "      spike (A sharp peak.) (11-12 s):\n        big\n"
        "      events (Steps taken.) (10-20 s):\n        1. step\n        2. turn\n"
        "      stimulus (A light flash.) (at 15 s)\n"
    ) in text


def test_indents_child_sources_below_their_parent(capture: Capture):
    child = Source("accelerometer", signals=[capture.acceleration("x")])
    sensor_range = child.annotate(Annotation("range", value="8 g"))
    task = capture.replace(
        inputs=[Record(sources=[Source("left wrist", sources=[child])])], input_annotations=[sensor_range]
    )

    text = _text(render(task, VerbosePromptRenderer()).input)

    assert text.startswith(
        "Input: 10 s window.\n"
        "Record 1:\n"
        "  Source: left wrist\n"
        "    Source: accelerometer\n"
        "      range: 8 g\n"
        "      Channel x: Wrist acceleration, unit g, 100 Hz, 10-20 s."
    )


def test_step_scope_gives_the_number_of_steps(capture: Capture):
    task = _step_count_task(capture, OrdinalAxis(), capture.label_set())
    [steps] = task.inputs[0].sources[0].signals
    task = capture.add(dataclasses.replace(task, scope=StepInterval(time_series=steps, start=0, stop=2)))

    assert _text(render(task, VerbosePromptRenderer()).input).startswith("Input: 2 steps.\n")


def _step_count_task(capture: Capture, time_axis: TimeAxis, label_set: LabelSet) -> ClassificationTask:
    steps = Signal(
        spec=TimeSeriesSpec(spec_type="count", name="Step count", unit_value=None, dtype="int32"),
        time_axis=time_axis,
        name="steps",
        data=[1, 2, 3],
    )
    return capture.add(
        ClassificationTask(
            inputs=[Record(sources=[Source("pedometer", signals=[steps])])], targets="sleep", label_set=label_set
        )
    )


def _steps(time_axis: TimeAxis) -> Signal:
    spec = TimeSeriesSpec(spec_type="count", name="Step count", unit_value=None, dtype="int32")
    return Signal(spec=spec, time_axis=time_axis, name="steps", data=[1, 2, 3])


def _sleep_stages() -> Signal:
    spec = TimeSeriesSpec(
        spec_type="sleep_stage", name="Sleep stage", unit_value=None, dtype="enum", categories=("awake", "deep")
    )
    return Signal(spec=spec, time_axis=OrdinalAxis(), name="stage", data=["awake", "deep"])


@pytest.mark.parametrize(
    ("make_signal", "line"),
    [
        pytest.param(lambda: _steps(OrdinalAxis()), "Channel steps: Step count.", id="without unit, rate or span"),
        pytest.param(_sleep_stages, "Channel stage: Sleep stage, categories awake/deep.", id="categories"),
        pytest.param(
            lambda: _steps(RegularAxis(period_us=Fraction(60_000_000))),
            "Channel steps: Step count, 0.0166667 Hz, 0-180 s.",
            id="rounded rate",
        ),
    ],
)
def test_channel_line(capture: Capture, make_signal, line):
    record = Record(sources=[Source("device", signals=[make_signal()])])
    task = capture.add(ClassificationTask(inputs=[record], targets="sleep", label_set=capture.label_set()))

    assert f"  Source: device\n    {line}" in _text(render(task, VerbosePromptRenderer()).input)


@pytest.mark.parametrize(
    ("annotations", "line"),
    [
        ([Annotation("name", value="sleeping")], "Label set: sleeping\n"),
        (
            [Annotation("description", value="Whether the subject is asleep.")],
            "Label set: Whether the subject is asleep.\n",
        ),
        ([], None),
    ],
)
def test_the_label_set_line_holds_what_the_label_set_has(capture: Capture, annotations, line):
    label_set = LabelSet(
        [Label(name="yes", description=None), Label(name="no", description=None)], annotations=annotations
    )
    text = _text(render(capture.replace(label_set=label_set, targets="yes"), VerbosePromptRenderer()).input)

    if line is None:
        assert "Label set" not in text
    else:
        assert f"Which label matches the input?\n{line}Options:\n  - yes\n  - no\n" in text


def test_option_with_a_line_break_fails(capture: Capture):
    task = capture.replace(label_set=capture.label_set(labels={"sitting\nstill": None, "sleep": None}))

    with pytest.raises(TimeFValidationError, match="line break"):
        render(task, VerbosePromptRenderer())


def test_shuffle_options_shuffles_the_options_but_not_the_reply(capture: Capture):
    task = capture.replace(input_annotations=[])
    renderer = VerbosePromptRenderer(shuffle_options=True)

    texts = {_text(render(task, renderer, random_seed=seed).input) for seed in range(10)}

    assert len(texts) > 1
    assert _text(render(task, renderer, random_seed=3).input) == _text(render(task, renderer, random_seed=3).input)
    assert render(task, renderer, random_seed=3).target == (TextPart("sleep"),)


def test_without_shuffle_options_the_seed_changes_nothing(capture: Capture):
    with_seed = render(capture.task, VerbosePromptRenderer(), random_seed=3)

    assert _text(with_seed.input) == _text(render(capture.task, VerbosePromptRenderer()).input)
