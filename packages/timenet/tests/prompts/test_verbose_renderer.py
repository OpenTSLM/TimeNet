from _prompt_capture import Capture
from pydantic import ValidationError
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import OptionSettings, TextPart, VerbosePromptRenderer, render
from timenet.types import Annotation, AnswerTask, Label, LabelSet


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


def test_without_shuffle_options_the_seed_changes_nothing(capture: Capture):
    with_seed = render(capture.task, VerbosePromptRenderer(), random_seed=3)

    assert _text(with_seed.input) == _text(render(capture.task, VerbosePromptRenderer()).input)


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
        if instruction == "Answer with one label.":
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
