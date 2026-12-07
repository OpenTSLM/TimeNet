from _prompt_capture import Capture
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import OptionMarker, OptionSettings, TextPart, VerbosePromptRenderer, render
from timenet.types import Annotation, AnswerTask, ClassificationTask, Label, LabelSet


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


def _many_labels(capture: Capture) -> ClassificationTask:
    return capture.replace(label_set=Capture.label_set(labels={f"l{i}": None for i in range(27)}), targets="l0")


def test_markers_in_front_of_the_options(capture: Capture):
    prompt = render(capture.task, VerbosePromptRenderer(options=OptionSettings(marker=OptionMarker.UPPER_LETTERS)))

    assert "  - A) light: Waking behavior" in _text(prompt.input)
    assert "  - D) sleep: Non-waking behavior." in _text(prompt.input)
    assert _text(prompt.target) == "sleep"


def test_bullet_and_separator(capture: Capture):
    renderer = VerbosePromptRenderer(
        options=OptionSettings(bullet="asterisk", marker="lower_roman", marker_separator="parens")
    )
    assert "  * (iv) sleep: Non-waking behavior." in _text(render(capture.task, renderer).input)

    renderer = VerbosePromptRenderer(options=OptionSettings(bullet="none", marker="numbers", marker_separator="dot"))
    assert "\n  4. sleep: Non-waking behavior." in _text(render(capture.task, renderer).input)


def test_marker_reply(capture: Capture):
    prompt = render(
        capture.task, VerbosePromptRenderer(options=OptionSettings(marker="upper_letters", reply_format="marker"))
    )

    assert _text(prompt.input).endswith("Answer with the letter of one option.")
    assert _text(prompt.target) == "D"


def test_marker_and_name_reply(capture: Capture):
    settings = OptionSettings(marker="upper_letters", marker_separator="parens", reply_format="marker_and_name")
    renderer = VerbosePromptRenderer(options=settings)
    prompt = render(capture.task, renderer)

    assert _text(prompt.input).endswith("Answer with the letter and the name of one option.")
    assert _text(prompt.target) == "(D) sleep"


def test_multi_label_marker_reply(capture: Capture):
    task = capture.replace(label_set=Capture.label_set(multi_label=True), targets=["sleep", "light"])
    prompt = render(task, VerbosePromptRenderer(options=OptionSettings(marker="numbers", reply_format="marker")))

    assert _text(prompt.input).endswith("Answer with the number of every option that applies, one per line.")
    assert _text(prompt.target) == "4\n1"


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
    for seed in range(30):
        prompt = render(capture.task, renderer, random_seed=seed)
        line = _sleep_line(_text(prompt.input)).strip().removeprefix("- ").removeprefix("* ")
        marker = line.removesuffix("sleep: Non-waking behavior.").strip()
        replies = {"sleep"} | ({f"{marker} sleep", marker.strip("().[]")} if marker else set())

        assert _text(prompt.target) in replies


def test_fixed_letters_with_27_labels_fail(capture: Capture):
    with pytest.raises(TimeFValidationError, match="at most 26"):
        render(_many_labels(capture), VerbosePromptRenderer(options=OptionSettings(marker="upper_letters")))


def test_random_marker_with_27_labels_renders(capture: Capture):
    task = _many_labels(capture)
    for seed in range(20):
        render(task, VerbosePromptRenderer(options=OptionSettings(marker="random")), random_seed=seed)


def test_a_random_reply_needs_the_answer_instruction():
    with pytest.raises(TimeFValidationError, match="render_answer_instructions"):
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
