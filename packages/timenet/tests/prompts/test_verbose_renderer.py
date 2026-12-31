from _prompt_capture import WALMSLEY, Capture
from pydantic import ValidationError
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import BasicPromptRenderer, OptionSettings, SignalPart, TextPart, VerbosePromptRenderer, render
from timenet.types import Annotation, AnswerTask, Label, LabelSet, TSGenerationTask


def _text(parts) -> str:
    return "\n".join(part.text for part in parts if isinstance(part, TextPart))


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
    renderer = VerbosePromptRenderer(options=OptionSettings(shuffle=True))

    texts = {_text(render(task, renderer, random_seed=seed).input) for seed in range(10)}

    assert len(texts) > 1
    assert _text(render(task, renderer, random_seed=3).input) == _text(render(task, renderer, random_seed=3).input)
    assert render(task, renderer, random_seed=3).target == (TextPart("sleep"),)


def test_without_shuffle_options_the_seed_changes_only_the_answer_instruction(capture: Capture):
    with_seed = render(capture.task, VerbosePromptRenderer(), random_seed=3)
    without_seed = render(capture.task, VerbosePromptRenderer())

    assert _text(with_seed.input).splitlines()[:-1] == _text(without_seed.input).splitlines()[:-1]


def _sleep_line(text: str) -> str:
    return next(line for line in text.splitlines() if line.endswith("sleep: Non-waking behavior."))


def test_the_reply_marker_follows_the_shuffled_order(capture: Capture):
    renderer = VerbosePromptRenderer(
        options=OptionSettings(shuffle=True, marker="upper_letters", reply_format="marker")
    )
    for seed in range(10):
        prompt = render(capture.task, renderer, random_seed=seed)

        assert _sleep_line(_text(prompt.input)) == f"  - {_text(prompt.target)}) sleep: Non-waking behavior."


def test_random_settings_agree_between_input_and_reply(capture: Capture):
    settings = OptionSettings(bullet="random", marker="random", marker_separator="random", reply_format="random")
    renderer = VerbosePromptRenderer(options=settings)
    forms = set()
    for seed in range(30):
        prompt = render(capture.task, renderer, random_seed=seed)
        text = _text(prompt.input)
        instruction = text.splitlines()[-1]
        # The marker with its separator, such as "(iv)", or "" without a marker.
        marker = (
            _sleep_line(text).strip().removeprefix("- ").removeprefix("* ").removesuffix("sleep: Non-waking behavior.")
        )
        if instruction.startswith("Answer with one label ("):
            forms.add("name")
            expected = "sleep"
        elif instruction.endswith("and the name of one option."):
            forms.add("marker and name")
            expected = f"{marker.strip()} sleep"
        else:
            forms.add("marker")
            expected = marker.strip().strip("().[]")

        assert _text(prompt.target) == expected
    assert forms == {"name", "marker", "marker and name"}


def test_a_random_reply_needs_the_answer_instruction():
    with pytest.raises(ValidationError, match="render_answer_instructions"):
        VerbosePromptRenderer(
            options=OptionSettings(marker="numbers", reply_format="random"), render_answer_instructions=False
        )


def test_option_settings_leave_an_answer_task_alone(capture: Capture):
    task = capture.add(AnswerTask(inputs=[capture.record], prompt="What is the subject doing?", targets="Sleeping."))
    marked = render(
        task, VerbosePromptRenderer(options=OptionSettings(marker="random", reply_format="marker")), random_seed=3
    )
    plain = render(task, VerbosePromptRenderer())

    assert (_text(marked.input), _text(marked.target)) == (_text(plain.input), _text(plain.target))


def _instruction(task, seed: int = 0) -> str:
    return _text(render(task, VerbosePromptRenderer(), random_seed=seed).input).splitlines()[-1]


@pytest.mark.parametrize(
    ("multi_label", "instruction"),
    [
        (False, "Answer with one label (yes, no)."),
        (True, 'Answer with every label that applies (yes, no), one per line. If no option applies, answer "None".'),
    ],
)
def test_the_answer_instruction_names_every_label_of_two(capture: Capture, multi_label: bool, instruction: str):
    label_set = capture.label_set(multi_label=multi_label, labels={"yes": None, "no": None})

    assert _instruction(capture.replace(label_set=label_set, targets="yes")) == instruction


def test_a_none_label_is_a_normal_option_of_a_marker_reply(capture: Capture):
    label_set = capture.label_set(multi_label=True, labels={"sleep": None, "None": None})
    renderer = VerbosePromptRenderer(options=OptionSettings(marker="numbers", reply_format="marker"))

    prompt = render(capture.replace(label_set=label_set, targets=["None"]), renderer)

    assert _text(prompt.input).splitlines()[-1] == "Answer with the number of every option that applies, one per line."
    assert _text(prompt.target) == "2"


def test_the_answer_instruction_names_two_labels_of_more_in_label_set_order(capture: Capture):
    instructions = {_instruction(capture.task, seed) for seed in range(20)}

    pairs = {(first, second) for first in WALMSLEY for second in WALMSLEY if first < second}
    assert instructions <= {f"Answer with one label ({first}, {second}, ...)." for first, second in pairs}
    assert len(instructions) > 1
    assert _instruction(capture.task, 3) == _instruction(capture.task, 3)


@pytest.mark.parametrize("renderer", [BasicPromptRenderer(), VerbosePromptRenderer()])
def test_generated_signals_are_only_in_the_reply(capture: Capture, renderer):
    task = capture.add(TSGenerationTask(prompt="Generate a wrist recording.", targets=(capture.record,)))
    prompt = render(task, renderer)

    assert not any(isinstance(part, SignalPart) for part in prompt.input)
    signals = [part.signal for part in prompt.target if isinstance(part, SignalPart)]
    assert [signal.to_arrow() for signal in signals] == [signal.to_arrow() for signal in capture.record.signals]
