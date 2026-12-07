import dataclasses
from fractions import Fraction

from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis, RegularAxis, TimeAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import SignalPart, TextPart, VerbosePromptRenderer, render
from timenet.types import (
    Annotation,
    AnswerTask,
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


def test_prompt_replaces_the_label_question_without_options(capture: Capture):
    renderer = VerbosePromptRenderer(render_options=False, render_answer_instructions=False)

    text = _text(render(capture.replace(prompt=_QUESTION), renderer).input)

    assert text.endswith(f"instructions: Use only the acceleration.\n{_QUESTION}\n{_LABEL_SET}")
    assert "Options" not in text


def test_answer_instructions_without_options_after_the_prompt(capture: Capture):
    renderer = VerbosePromptRenderer(render_options=False)

    text = _text(render(capture.replace(prompt=_QUESTION), renderer).input)

    assert text.endswith(f"Use only the acceleration.\n{_QUESTION}\n{_LABEL_SET}\nAnswer with one label.")


def test_writes_the_options_after_the_prompt(capture: Capture):
    text = _text(render(capture.replace(prompt=_QUESTION), VerbosePromptRenderer()).input)

    assert f"Use only the acceleration.\n{_QUESTION}\n{_LABEL_SET}\nOptions:\n  - light: " in text
    assert "Which label matches" not in text
    assert text.endswith("Answer with one label.")


def test_described(capture: Capture):
    parts = render(capture.task, VerbosePromptRenderer()).input
    text = _text(parts)

    assert sum(isinstance(part, SignalPart) for part in parts) == 3
    for expected in (
        "10 s window",
        "Axivity AX3",
        "placement: dominant wrist",
        "unit g",
        "100 Hz",
        "- sedentary: Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture.",
        f"{_LABEL_SET}\nOptions:",
        "Answer with one label.",
    ):
        assert expected in text
    for hidden in ("P001", "sleeping", "12345"):
        assert hidden not in text


def test_indents_each_line_below_its_owner(capture: Capture):
    first, _, second, _, _, _, last = render(capture.task, VerbosePromptRenderer()).input

    assert first == TextPart(
        "Input: 10 s window.\n"
        "Record 1:\n"
        "  age_band: 38-52\n"
        "  Source: Axivity AX3\n"
        "    placement: dominant wrist\n"
        "    Channel x: Wrist acceleration, unit g, 100 Hz, 10-20 s.\n"
        "      axis_note: x points along the forearm"
    )
    assert second == TextPart("    Channel y: Wrist acceleration, unit g, 100 Hz, 10-20 s.")
    assert isinstance(last, TextPart)
    assert last.text.startswith("Context:\n  instructions: Use only the acceleration.\nQuestion:")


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


def test_writes_times_without_rounding(capture: Capture):
    spike = capture.x.annotate(Annotation("spike", span=TimeInterval.seconds(10.123456, 19.5)))

    text = _text(render(capture.replace(input_annotations=[spike]), VerbosePromptRenderer()).input)

    assert "spike (10.123456-19.5 s)" in text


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


def test_described_leaves_out_empty_fields(capture: Capture):
    task = _step_count_task(capture, OrdinalAxis(), capture.label_set(labels={"sleep": None, "awake": None}))

    text = _text(render(task, VerbosePromptRenderer()).input)

    for missing in ("unit", "Hz", "window", "(", "sleep:"):
        assert missing not in text
    assert "Options:\n  - sleep\n  - awake\n" in text


def test_described_lists_the_categories_of_an_enum_signal(capture: Capture):
    stage = Signal(
        spec=TimeSeriesSpec(
            spec_type="sleep_stage", name="Sleep stage", unit_value=None, dtype="enum", categories=("awake", "deep")
        ),
        time_axis=OrdinalAxis(),
        name="stage",
        data=["awake", "deep"],
    )
    task = capture.add(
        ClassificationTask(
            inputs=[Record(sources=[Source("hypnogram", signals=[stage])])],
            targets="sleep",
            label_set=capture.label_set(),
        )
    )

    assert "Channel stage: Sleep stage, categories awake/deep." in _text(render(task, VerbosePromptRenderer()).input)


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
        assert f"Which label matches the input?\n{line}Options:" in text


def test_described_rounds_the_rate(capture: Capture):
    task = _step_count_task(capture, RegularAxis(period_us=Fraction(60_000_000)), capture.label_set())

    assert "Channel steps: Step count, 0.0166667 Hz, 0-180 s." in _text(render(task, VerbosePromptRenderer()).input)


def test_target_with_rationale(capture: Capture):
    task = capture.replace(prompt=_QUESTION, rationale="Still for 10 s.")

    assert render(task, VerbosePromptRenderer()).target == (TextPart("Still for 10 s.\n\nsleep"),)


def test_target_label_with_a_line_break_fails(capture: Capture):
    labels = {"sitting\nstill": None, "moving": None}
    task = capture.replace(prompt=_QUESTION, targets="sitting\nstill", label_set=capture.label_set(labels=labels))
    renderer = VerbosePromptRenderer(render_options=False)

    with pytest.raises(TimeFValidationError, match="line break"):
        render(task, renderer)


def test_option_with_a_line_break_fails(capture: Capture):
    task = capture.replace(label_set=capture.label_set(labels={"sitting\nstill": None, "sleep": None}))

    with pytest.raises(TimeFValidationError, match="line break"):
        render(task, VerbosePromptRenderer())


def test_answer_task_ends_with_its_prompt_without_options(capture: Capture):
    task = capture.add(
        AnswerTask(inputs=[capture.record], prompt=_QUESTION, targets="Sleeping.", rationale="No movement.")
    )
    renderer = VerbosePromptRenderer()

    prompt = render(task, renderer)
    text = _text(prompt.input)

    assert text.endswith(f"    Channel z: Wrist acceleration, unit g, 100 Hz, 0-30 s.\n{_QUESTION}")
    assert "Options" not in text
    assert prompt.target == (TextPart("No movement.\n\nSleeping."),)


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


def test_repr_shows_every_setting():
    assert repr(VerbosePromptRenderer(shuffle_options=True)) == (
        "VerbosePromptRenderer(render_options=True, render_answer_instructions=True, shuffle_options=True)"
    )
