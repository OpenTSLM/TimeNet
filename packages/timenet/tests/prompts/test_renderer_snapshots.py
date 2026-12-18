"""Snapshots of the built-in renderers, each case a renderer with its settings and a task that shows them.

Run ``pytest --update-prompt-snapshots`` to rewrite them after a renderer change.
"""

from collections.abc import Callable
import dataclasses
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path

from _prompt_capture import ACCELERATION, WALMSLEY, Capture
import numpy as np
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis, RegularAxis, TimeAxis
from timenet.prompts import (
    BasicPromptRenderer,
    OptionSettings,
    PromptRenderer,
    VerbosePromptRenderer,
    build_prompt_renderer,
)
from timenet.testing import assert_prompt_snapshot
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    StepInterval,
    Task,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
)


SNAPSHOTS = Path(__file__).parent / "snapshots"


def _long_record() -> Record:
    """600 s of wrist acceleration at 50 Hz: a slow wave, a fast ripple and two spikes.

    Its 30,000 values are more than a plot draws one by one, so the snapshot shows the band and the median. Each
    bucket spans 0.6 s, so it holds several periods of the ripple.
    """
    seconds = np.arange(30_000) / 50
    values = np.sin(2 * np.pi * seconds / 300) + 0.3 * np.sin(2 * np.pi * 7.3 * seconds)
    values[[7_500, 21_000]] = 3
    signal = Signal(spec=ACCELERATION, time_axis=RegularAxis.from_rate_hz(50), name="x", data=values.astype(np.float32))
    return Record(sources=[Source("Axivity AX3", signals=[signal])])


def _answer_task(capture: Capture) -> Task:
    return capture.add(
        AnswerTask(
            inputs=[_long_record()],
            prompt="What is the subject doing?",
            targets=["Walking.", "Stopping twice."],
            rationale="A slow sway, with two short peaks.",
        )
    )


def _annotated_task(capture: Capture) -> Task:
    """A classification task with every kind of annotation, and a Source below a Source.

    It holds text lists with and without a span, a span and a time point, a description, and a text value with a
    line break.
    """
    accelerometer = Source("accelerometer", signals=[Capture.acceleration("x")])
    wrist = Source("left wrist", sources=[accelerometer])
    record = Record(sources=[wrist])
    [x] = accelerometer.signals
    annotations = [
        record.annotate(Annotation("steps", value=["sit down", "stand up"])),
        record.annotate(Annotation("events", value=["step", "turn"], span=TimeInterval.seconds(10, 20))),
        wrist.annotate(Annotation("placement", value="left wrist", description="Where the device was worn.")),
        accelerometer.annotate(Annotation("range", value="8 g")),
        x.annotate(Annotation("spike", value="big", span=TimeInterval.seconds(11, 12))),
        x.annotate(Annotation("stimulus", span=TimePoint.seconds(15))),
        x.annotate(Annotation("note", value="line one:\nline two", span=TimeInterval.seconds(11, 12))),
    ]
    return capture.add(
        ClassificationTask(
            inputs=[record],
            scope=TimeInterval.seconds(10, 20),
            targets="sleep",
            label_set=capture.label_set(),
            input_annotations=annotations,
        )
    )


def _classification_task(capture: Capture) -> Task:
    return capture.task


def _prompted_task(capture: Capture) -> Task:
    """The classification task with its own prompt, which replaces the question from the label set."""
    return capture.replace(prompt="What is the subject doing?")


def _task_with_options_in_prompt(capture: Capture) -> Task:
    """The classification task with a prompt that lists the labels and says how to answer, as TSAQA prompts do."""
    labels = ", ".join(WALMSLEY)
    return capture.replace(prompt=f"What is the subject doing? Choose one of: {labels}. Answer with the label only.")


def _step_count(time_axis: TimeAxis, name: str = "steps") -> Signal:
    spec = TimeSeriesSpec(spec_type="count", name="Step count", unit_value=None, dtype="int32")
    return Signal(spec=spec, time_axis=time_axis, name=name, data=[1, 2, 3])


def _step_scope_task(capture: Capture) -> Task:
    """A task whose scope is the first two steps of an ordinal Signal."""
    steps = _step_count(OrdinalAxis())
    task = capture.add(
        ClassificationTask(
            inputs=[Record(sources=[Source("pedometer", signals=[steps])])],
            targets="sleep",
            label_set=capture.label_set(),
        )
    )
    return capture.add(dataclasses.replace(task, scope=StepInterval(time_series=steps, start=0, stop=2)))


def _channels_task(capture: Capture) -> Task:
    """A task with a Signal without unit, rate or span, an enum Signal, and a Signal at a rate to round."""
    stages = Signal(
        spec=TimeSeriesSpec(
            spec_type="sleep_stage", name="Sleep stage", unit_value=None, dtype="enum", categories=("awake", "deep")
        ),
        time_axis=OrdinalAxis(),
        name="stage",
        data=["awake", "deep"],
    )
    signals = [_step_count(OrdinalAxis()), stages, _step_count(RegularAxis(period_us=Fraction(60_000_000)), "minutes")]
    record = Record(sources=[Source("device", signals=signals)])
    return capture.add(ClassificationTask(inputs=[record], targets="sleep", label_set=capture.label_set()))


def _multi_label_task(capture: Capture) -> Task:
    """The classification task with a multi-label label set and two targets."""
    return capture.replace(label_set=Capture.label_set(multi_label=True), targets=["sleep", "light"])


@dataclass(frozen=True)
class SnapshotCase:
    """A renderer with its settings, and the task to render with it."""

    renderer: PromptRenderer
    make_task: Callable[[Capture], Task]
    """Builds the task in the capture's dataset."""
    description: str
    """What the case shows, for a reviewer of the snapshot. It goes below the title of ``prompt.md``."""


SNAPSHOT_CASES: dict[str, SnapshotCase] = {
    "basic/classification": SnapshotCase(
        BasicPromptRenderer(),
        _classification_task,
        description=(
            "The basic renderer on a classification task without its own prompt: the default question, with the "
            "options on one line."
        ),
    ),
    "basic/prompted": SnapshotCase(
        BasicPromptRenderer(),
        _prompted_task,
        description=(
            "The basic renderer on a classification task with its own prompt: the prompt as it is, then the options "
            "on one line."
        ),
    ),
    "basic/annotated": SnapshotCase(
        BasicPromptRenderer(),
        _annotated_task,
        description=(
            "The basic renderer with every kind of annotation: a Signal's annotations go into its caption, and a text"
            " list becomes a numbered list."
        ),
    ),
    "basic/answer": SnapshotCase(
        BasicPromptRenderer(),
        _answer_task,
        description=(
            "The basic renderer on an answer task: the task's prompt as the question, and a reply with the rationale "
            "and two targets."
        ),
    ),
    "basic-prompt-only/prompted": SnapshotCase(
        BasicPromptRenderer(show_options=False),
        _task_with_options_in_prompt,
        description=(
            "The basic renderer without the options line, on a task whose own prompt lists the options and says how "
            "to answer, as TSAQA prompts do."
        ),
    ),
    "verbose/classification": SnapshotCase(
        VerbosePromptRenderer(),
        _classification_task,
        description=(
            "The verbose renderer with its default settings: the Records, Sources and Signals, the label set, and the"
            " options as a list."
        ),
    ),
    "verbose/annotated": SnapshotCase(
        VerbosePromptRenderer(),
        _annotated_task,
        description=(
            "Every kind of annotation: text lists with and without a span, a span, a time point, a description, and a"
            " value with a line break. A Source sits below a Source."
        ),
    ),
    "verbose/answer": SnapshotCase(
        VerbosePromptRenderer(),
        _answer_task,
        description=(
            "An answer task with a Signal of 30,000 values, so the plot shows a band and the median. The reply holds "
            "the rationale and two targets."
        ),
    ),
    "verbose/prompted": SnapshotCase(
        VerbosePromptRenderer(),
        _prompted_task,
        description=(
            "A task with its own prompt, which replaces the question from the label set. The options and the answer "
            "instruction still follow it."
        ),
    ),
    "verbose/step-scope": SnapshotCase(
        VerbosePromptRenderer(), _step_scope_task, description="A scope in steps of an ordinal Signal, not in seconds."
    ),
    "verbose/channels": SnapshotCase(
        VerbosePromptRenderer(),
        _channels_task,
        description=(
            "A Signal without unit, rate or span, an enum Signal with its categories, and a rate that the renderer "
            "rounds."
        ),
    ),
    "verbose-letter-markers/classification": SnapshotCase(
        VerbosePromptRenderer(options=OptionSettings(marker="upper_letters", reply_format="marker")),
        _classification_task,
        description="Upper-case letter markers, and a reply that gives only the marker.",
    ),
    "verbose-roman-markers-and-names/classification": SnapshotCase(
        VerbosePromptRenderer(
            options=OptionSettings(
                bullet="asterisk", marker="lower_roman", marker_separator="parens", reply_format="marker_and_name"
            )
        ),
        _classification_task,
        description=(
            "Asterisk bullets, lower-case Roman numerals in parentheses, and a reply that gives the marker and the "
            "name."
        ),
    ),
    "verbose-number-markers/multi-label": SnapshotCase(
        VerbosePromptRenderer(
            options=OptionSettings(bullet="none", marker="numbers", marker_separator="dot", reply_format="marker")
        ),
        _multi_label_task,
        description="A multi-label task with number markers and no bullet. The reply gives one marker per line.",
    ),
    "verbose-prompt-only/prompted": SnapshotCase(
        VerbosePromptRenderer(options=OptionSettings(show=False), render_answer_instructions=False),
        _task_with_options_in_prompt,
        description=(
            "A task whose own prompt lists the options and says how to answer, as TSAQA prompts do, so the renderer "
            "adds neither."
        ),
    ),
}
"""Each snapshot folder, with the renderer and its settings, and the task to render. Connectors use
``SNAPSHOT_RENDERERS`` instead."""


@pytest.mark.parametrize("case", sorted(SNAPSHOT_CASES))
def test_renderer_snapshot(capture: Capture, case: str, update_prompt_snapshots: bool):
    snapshot_case = SNAPSHOT_CASES[case]

    assert_prompt_snapshot(
        snapshot_case.make_task(capture),
        snapshot_case.renderer,
        SNAPSHOTS / case,
        update=update_prompt_snapshots,
        description=snapshot_case.description,
    )


@pytest.mark.parametrize("case", sorted(SNAPSHOT_CASES))
def test_a_renderer_is_built_again_from_its_settings_as_json(case: str):
    renderer = SNAPSHOT_CASES[case].renderer
    assert isinstance(renderer, BasicPromptRenderer | VerbosePromptRenderer)

    settings = json.loads(json.dumps(renderer.model_dump(mode="json")))

    assert build_prompt_renderer(settings) == renderer
