from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Source
from timenet.errors import TimeFValidationError
from timenet.prompts import (
    BasicPromptRenderer,
    RenderedPrompt,
    SignalPart,
    TextPart,
    render,
)
from timenet.types import Annotation, AnswerTask, TimeInterval


_QUESTION = "What is the subject doing?"


def _text(parts) -> str:
    return "\n".join(part.text for part in parts if isinstance(part, TextPart))


def test_without_a_prompt_asks_the_label_question(capture: Capture):
    x, y, z, question = render(capture.task, BasicPromptRenderer()).input

    assert isinstance(x, SignalPart)
    assert x.caption == "axis_note: x points along the forearm"
    assert isinstance(y, SignalPart)
    assert isinstance(z, SignalPart)
    assert (y.caption, z.caption) == (None, None)
    assert question == TextPart(
        "age_band: 38-52\n"
        "placement: dominant wrist\n"
        "instructions: Use only the acceleration.\n"
        "Which label matches the input?\n"
        "Options:\n"
        "- light\n"
        "- moderate-vigorous\n"
        "- sedentary\n"
        "- sleep\n"
        "Answer with one label."
    )


def test_multi_label_answer_sentence(capture: Capture):
    task = capture.replace(targets=("sleep",), label_set=capture.label_set(multi_label=True))

    assert _text(render(task, BasicPromptRenderer()).input).endswith(
        'Answer with every label that applies, one per line. If no option applies, answer "None".'
    )


def test_shuffle_options_shuffles_the_options_but_not_the_reply(capture: Capture):
    task = capture.replace(input_annotations=[])
    renderer = BasicPromptRenderer(shuffle_options=True)

    questions = {_text(render(task, renderer, random_seed=seed).input) for seed in range(10)}

    assert len(questions) > 1
    assert _text(render(task, renderer, random_seed=3).input) == _text(render(task, renderer, random_seed=3).input)
    assert render(task, renderer, random_seed=3).target == (TextPart("sleep"),)


def test_without_shuffle_options_the_seed_changes_nothing(capture: Capture):
    with_seed = render(capture.task, BasicPromptRenderer(), random_seed=3)

    assert _text(with_seed.input) == _text(render(capture.task, BasicPromptRenderer()).input)


def test_shuffle_options_keeps_the_tasks_own_prompt(capture: Capture):
    task = capture.replace(prompt=_QUESTION)

    texts = {
        _text(render(task, BasicPromptRenderer(shuffle_options=True), random_seed=seed).input) for seed in range(10)
    }

    assert len(texts) > 1
    assert all(f"\n{_QUESTION}\nOptions:\n" in text for text in texts)


def test_repr_shows_the_settings():
    assert repr(BasicPromptRenderer()) == "BasicPromptRenderer(shuffle_options=False, show_options=True)"
    assert (
        repr(BasicPromptRenderer(shuffle_options=True, show_options=False))
        == "BasicPromptRenderer(shuffle_options=True, show_options=False)"
    )


def test_writes_the_annotations_of_child_sources(capture: Capture):
    child = Source("accelerometer", signals=[capture.acceleration("x")])
    sensor_range = child.annotate(Annotation("range", value="8 g"))
    record = Record(sources=[Source("left wrist", sources=[child])])
    task = capture.replace(inputs=[record], input_annotations=[sensor_range])

    text = _text(render(task, BasicPromptRenderer()).input)

    assert text.startswith("range: 8 g\n")


def test_target_with_rationale(capture: Capture):
    task = capture.replace(prompt=_QUESTION, rationale="Still for 10 s.")

    assert render(task, BasicPromptRenderer()).target == (TextPart("Still for 10 s.\n\nsleep"),)


def test_text_list_annotation_gets_numbered_lines(capture: Capture):
    steps = capture.record.annotate(Annotation("steps", value=["sit down", "stand up"]))

    text = _text(render(capture.replace(input_annotations=[steps]), BasicPromptRenderer()).input)

    assert text.startswith("steps:\n1. sit down\n2. stand up\n")


def test_number_annotation_gets_its_unit_and_a_marker_its_key(capture: Capture):
    weight = capture.record.annotate(Annotation("weight", value=70, unit="kilogram"))
    stimulus = capture.record.annotate(Annotation("stimulus", span=TimeInterval.seconds(12, 13)))
    task = capture.replace(input_annotations=[weight, stimulus])

    text = _text(render(task, BasicPromptRenderer()).input)

    assert text.startswith("weight: 70 kg\nstimulus\n")


def test_list_item_with_a_line_break_fails(capture: Capture):
    steps = capture.record.annotate(Annotation("steps", value=["a", "b\nc"]))

    with pytest.raises(TimeFValidationError, match="line break"):
        render(capture.replace(input_annotations=[steps]), BasicPromptRenderer())


def test_a_label_with_a_comma_is_one_option(capture: Capture):
    task = capture.replace(targets="a, b", label_set=capture.label_set(labels={"a, b": None, "c": None}))

    assert "Options:\n- a, b\n- c\n" in _text(render(task, BasicPromptRenderer()).input)


def test_target_label_with_a_line_break_fails(capture: Capture):
    labels = {"sitting\nstill": None, "moving": None}
    task = capture.replace(prompt=_QUESTION, targets="sitting\nstill", label_set=capture.label_set(labels=labels))

    with pytest.raises(TimeFValidationError, match="line break"):
        render(task, BasicPromptRenderer())


def test_option_with_a_line_break_fails(capture: Capture):
    task = capture.replace(label_set=capture.label_set(labels={"sitting\nstill": None, "sleep": None}))

    with pytest.raises(TimeFValidationError, match="line break"):
        render(task, BasicPromptRenderer())


@pytest.mark.parametrize("none_label", ["None", "NONE", "None of the above"])
def test_a_none_label_replaces_the_instruction_for_no_label(capture: Capture, none_label: str):
    label_set = capture.label_set(labels={none_label: None, "sleep": None}, multi_label=True)

    prompt = render(capture.replace(label_set=label_set, targets=[none_label]), BasicPromptRenderer())

    assert _text(prompt.input).endswith("Answer with every label that applies, one per line.")
    assert _text(prompt.target) == none_label


def test_an_empty_target_has_no_reply_if_the_label_set_has_a_none_label(capture: Capture):
    label_set = capture.label_set(labels={"None": None, "sleep": None}, multi_label=True)

    assert _text(render(capture.replace(label_set=label_set, targets=[]), BasicPromptRenderer()).target) == ""


def test_answer_task_asks_its_prompt_and_replies_with_the_answers(capture: Capture):
    task = capture.add(
        AnswerTask(
            inputs=[capture.record],
            prompt=_QUESTION,
            targets=["Sleeping.", "Lying still."],
            rationale="No movement.",
            input_annotations=[capture.age_band],
        )
    )

    prompt = render(task, BasicPromptRenderer())

    *signals, question = prompt.input
    assert [type(part) for part in signals] == [SignalPart, SignalPart, SignalPart]
    assert question == TextPart(f"age_band: 38-52\n{_QUESTION}")
    assert prompt.target == (TextPart("No movement.\n\nSleeping.\nLying still."),)


def test_answer_task_without_a_prompt_asks_nothing_more(capture: Capture):
    task = capture.add(AnswerTask(inputs=[capture.record], targets="Sleeping.", input_annotations=[capture.age_band]))

    assert render(task, BasicPromptRenderer()).input[-1] == TextPart("age_band: 38-52")


def test_answer_task_without_inputs(capture: Capture):
    task = capture.add(AnswerTask(prompt="What is 2 + 2?", targets="4"))

    assert render(task, BasicPromptRenderer()) == RenderedPrompt(
        input=(TextPart("What is 2 + 2?"),), target=(TextPart("4"),)
    )
