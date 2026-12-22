from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import PromptBuilder, views
from timenet.prompts.views import (
    AnnotationView,
    AnswerInputView,
    ClassificationInputView,
    StepIntervalView,
    TimeIntervalView,
    build_view,
)
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    LabelSet,
    ScalarPredictionTask,
    StepInterval,
    TimeInterval,
    TimeSeriesSpec,
)


# The dataset warns about a scope that runs past the data, and keeps it.
IGNORE_SPAN_WARNING = pytest.mark.filterwarnings("ignore::timenet.errors.SpanOutsideWindowWarning")


def test_input_view_of_a_scoped_task(capture: Capture):
    values = build_view(capture.task).input_view

    assert isinstance(values, ClassificationInputView)
    assert values.scope == TimeIntervalView(start_us=10_000_000, end_us=20_000_000)
    [record] = values.input_records
    assert [source.name for source in record.sources] == ["Axivity AX3"]
    assert values.dataset_annotations == (AnnotationView(key="instructions", value="Use only the acceleration."),)
    assert values.prompt is None
    assert values.label_set.name == "walmsley_2020"
    assert values.label_set.description == "Movement behavior."


def test_input_records_keep_the_task_order_and_have_no_scope(capture: Capture):
    first = Record(sources=[Source("first", signals=[capture.acceleration("x")])])
    second = Record(sources=[Source("second", signals=[capture.acceleration("y")])])
    task = capture.add(ClassificationTask(inputs=[second, first], targets="sleep", label_set=capture.label_set()))

    values = build_view(task).input_view

    assert [[source.name for source in record.sources] for record in values.input_records] == [["second"], ["first"]]
    assert values.scope is None


def test_step_scope_view(capture: Capture):
    steps = Signal.from_values(
        list(range(10)),
        spec=TimeSeriesSpec(spec_type="step_count", name="Steps", unit_value=None),
        name="steps",
        time_axis=OrdinalAxis(),
    )
    record = Record(sources=[Source("pedometer", signals=[steps])])
    task = capture.replace(
        inputs=[record], input_annotations=[], scope=StepInterval(time_series=steps, start=2, stop=5)
    )

    assert build_view(task).input_view.scope == StepIntervalView(start=2, stop=5)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        pytest.param(lambda c: c.replace(prompt="  "), "prompt", id="blank-prompt"),
        # The dataset only warns about a scope outside the data, and the view rejects it.
        pytest.param(
            lambda c: c.replace(scope=TimeInterval.seconds(100, 110)),
            "no input signal",
            id="scope-outside",
            marks=IGNORE_SPAN_WARNING,
        ),
    ],
)
def test_input_view_rejects(capture: Capture, change, message):
    with pytest.raises(TimeFValidationError, match=message):
        build_view(change(capture))


def test_build_view_keeps_the_label_order(capture: Capture):
    task = capture.replace(input_annotations=[])

    built = build_view(task)

    assert isinstance(built.input_view, ClassificationInputView)
    assert [label.name for label in built.input_view.label_set.labels] == [
        "light",
        "moderate-vigorous",
        "sedentary",
        "sleep",
    ]


def label_set_with(*annotations: Annotation) -> LabelSet:
    return LabelSet(["sleep", "light"], annotations=list(annotations))


@pytest.mark.parametrize(
    ("label_set", "message"),
    [
        pytest.param(label_set_with(Annotation("name", value="  ")), "'name' annotation is blank", id="blank-name"),
        pytest.param(
            label_set_with(Annotation("description", value=["a", "b"])), "must hold text", id="text-list-description"
        ),
        pytest.param(
            label_set_with(Annotation("name", value="a"), Annotation("name", value="b")),
            "more than one 'name'",
            id="two-names",
        ),
    ],
)
def test_label_set_name_and_description_follow_the_convention(capture: Capture, label_set, message):
    with pytest.raises(TimeFValidationError, match=message):
        build_view(capture.replace(label_set=label_set))


def test_text_only_renderer_cannot_silently_drop_a_numeric_reply(capture: Capture):
    target_view = build_view(capture.add(ScalarPredictionTask(inputs=[capture.record], targets=[1.5]))).target_view

    with pytest.raises(TimeFValidationError, match="target of type float"):
        target_view.text_targets_or_raise()
    with pytest.raises(TimeFValidationError, match="takes text, got float"):
        PromptBuilder().add_text(*target_view.targets)  # ty: ignore[invalid-argument-type]


def test_view_needs_a_task_in_a_dataset(capture: Capture):
    task = ClassificationTask(inputs=[capture.record], targets="sleep", label_set=capture.label_set())

    with pytest.raises(TimeFValidationError, match="dataset first"):
        build_view(task)


def test_answer_task_has_views_without_a_label_set(capture: Capture):
    task = capture.add(
        AnswerTask(
            inputs=[capture.record],
            prompt="What is the subject doing?",
            targets=["Sleeping.", "Lying still."],
            rationale="No movement.",
        )
    )

    view = build_view(task)

    assert isinstance(view.input_view, AnswerInputView)
    assert (view.target_view.targets, view.target_view.rationale) == (("Sleeping.", "Lying still."), "No movement.")


def test_task_without_inputs_needs_a_prompt(capture: Capture):
    with_prompt = capture.add(AnswerTask(prompt="What is 2 + 2?", targets="4"))

    assert build_view(with_prompt).input_view.input_records == ()
    with pytest.raises(TimeFValidationError, match="an input Record or a prompt"):
        build_view(capture.add(AnswerTask(targets="4")))


def _target_view(task: ClassificationTask) -> views.TaskTargetView:
    return build_view(task).target_view


def test_target_view(capture: Capture):
    task = capture.replace(rationale="Still for 10 s.")

    view = build_view(task)
    input_view, target = view.input_view, view.target_view

    assert (target.input_view, target.targets, target.rationale) == (input_view, ("sleep",), "Still for 10 s.")


def test_target_view_from_target_annotations(capture: Capture):
    first = capture.record.annotate(Annotation("label", value="sleep"))
    second = capture.record.annotate(Annotation("label", value="light"))
    task = capture.replace(
        targets=None, target_annotations=[first, second], label_set=capture.label_set(multi_label=True)
    )

    assert _target_view(task).targets == ("sleep", "light")


def test_empty_multi_label_target(capture: Capture):
    target = _target_view(capture.replace(targets=(), label_set=capture.label_set(multi_label=True)))

    assert target.targets == ()


@pytest.mark.parametrize(
    ("change", "message"),
    [
        pytest.param(lambda c: c.replace(rationale="  "), "rationale", id="blank-rationale"),
        pytest.param(
            lambda c: c.add(
                AnswerTask(
                    inputs=[c.record],
                    prompt="What is the subject doing?",
                    target_annotations=[c.record.annotate(Annotation("answers", value=["sleeping", "lying"]))],
                )
            ),
            "must be text",
            id="text-list-answer",
        ),
    ],
)
def test_target_view_rejects(capture: Capture, change, message):
    with pytest.raises(TimeFValidationError, match=message):
        _target_view(change(capture))
