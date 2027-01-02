"""Snapshots of the built-in renderers, each case a renderer with its settings and a task that shows them.

Run ``pytest --update-prompt-snapshots`` to rewrite them after a renderer change.
"""

from collections.abc import Callable, Sequence
import dataclasses
from dataclasses import dataclass
from datetime import UTC, datetime
from fractions import Fraction
import json
from pathlib import Path
from typing import Literal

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
from timenet.testing import assert_prompt_snapshot, assert_record_snapshot
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    ForecastingTask,
    LocalizationMode,
    ScalarPredictionTask,
    StepInterval,
    StepPoint,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    TimeOrigin,
    TimePoint,
    TimeSeriesSpec,
    TSCorrespondenceTask,
    TSEditingTask,
    TSGenerationTask,
    ureg,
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
    line break. The Record has a start time, and metadata at each level, which only the record snapshot shows.
    """
    x = Capture.acceleration("x", metadata={"gain": 2})
    accelerometer = Source("accelerometer", signals=[x], metadata={"serial": "AX3-17"})
    gyroscope = Source("gyroscope", metadata={"status": "removed before the recording"})
    wrist = Source("left wrist", sources=[accelerometer, gyroscope])
    record = Record(
        sources=[wrist],
        start_time=TimeOrigin(datetime(2026, 3, 1, 8, 30, tzinfo=UTC)),
        metadata={
            "subject": {"age": 27, "gender": "M"},
            "lab_values": list(range(40)),
            "meals": [{"type": "lunch", "calories": calories} for calories in range(100, 600, 100)],
        },
    )
    annotations = [
        record.annotate(Annotation("steps", value=["sit down", "stand up"])),
        record.annotate(Annotation("events", value=["step", "turn"], span=TimeInterval.seconds(10, 20))),
        wrist.annotate(Annotation("placement", value="left wrist", description="Where the device was worn.")),
        accelerometer.annotate(Annotation("range", value="8 g")),
        x.annotate(Annotation("spike", value="big", span=TimeInterval.seconds(11, 12))),
        x.annotate(
            Annotation(
                "stimulus",
                span=TimePoint.seconds(15),
                metadata={"protocol": "tone"},
                occurrence_metadata={"rater": "A"},
            )
        ),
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


def _step_count(time_axis: TimeAxis, name: str = "steps", counts: Sequence[int] = (1, 2, 3)) -> Signal:
    spec = TimeSeriesSpec(spec_type="count", name="Step count", unit_value=None, dtype="int32")
    return Signal(spec=spec, time_axis=time_axis, name=name, data=list(counts))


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


def _wrist_record(*channels: Literal["x", "y", "z"]) -> Record:
    """A Record with the given acceleration channels of one device."""
    return Record(sources=[Source("Axivity AX3", signals=[Capture.acceleration(name) for name in channels])])


def _acceleration_record(**channels: np.ndarray) -> Record:
    """A Record with the given values as the channels of one device, at 100 Hz."""
    signals = [
        Signal(spec=ACCELERATION, time_axis=RegularAxis.from_rate_hz(100), name=name, data=values.astype(np.float32))
        for name, values in channels.items()
    ]
    return Record(sources=[Source("Axivity AX3", signals=signals)])


def _pulses(*intervals_s: tuple[float, float], duration_s: int = 30) -> np.ndarray:
    """Values at 100 Hz that are 1 in each interval and 0 elsewhere."""
    values = np.zeros(duration_s * 100)
    for start_s, end_s in intervals_s:
        values[round(start_s * 100) : round(end_s * 100)] = 1
    return values


def _scalar_task(capture: Capture) -> Task:
    """A scalar task without a prompt. The answer is the mean of the ramp from 0 to 2.999 g."""
    return capture.add(
        ScalarPredictionTask(
            inputs=[_wrist_record("x")], target_name="mean_acceleration", unit="standard_gravity", targets=1.4995
        )
    )


def _prompted_scalar_task(capture: Capture) -> Task:
    return capture.add(
        ScalarPredictionTask(
            inputs=[_wrist_record("x")],
            prompt="What is the highest acceleration in this recording?",
            target_name="peak_acceleration",
            unit="standard_gravity",
            targets=2.999,
        )
    )


_KNOCK = (3, 3.05)
_SHAKE = (12, 14)


def _localization_task(capture: Capture) -> Task:
    """A sparse task whose answers are a point on one of two channels and an interval on both."""
    record = _acceleration_record(x=_pulses(_KNOCK, _SHAKE), y=_pulses(_SHAKE))
    [x, _] = record.sources[0].signals
    return capture.add(
        TemporalLocalizationTask(
            inputs=[record],
            prompt="When is the sensor knocked or shaken?",
            targets=[TimePoint.seconds(3, time_series=(x,)), TimeInterval.seconds(*_SHAKE)],
        )
    )


def _localization_task_without_events(capture: Capture) -> Task:
    """An exhaustive task whose empty target says that the recording holds no event."""
    return capture.add(
        TemporalLocalizationTask(
            inputs=[_acceleration_record(x=_pulses())],
            prompt="When is the sensor knocked or shaken?",
            targets=[],
            mode=LocalizationMode.EXHAUSTIVE,
        )
    )


def _step_localization_task(capture: Capture) -> Task:
    steps = _step_count(OrdinalAxis(), counts=[0, 0, 12, 15, 11, 0, 0, 9, 0])
    return capture.add(
        TemporalLocalizationTask(
            inputs=[Record(sources=[Source("pedometer", signals=[steps])])],
            prompt="Where does the subject walk?",
            targets=[StepInterval(time_series=steps, start=2, stop=5), StepPoint(time_series=steps, start=7)],
        )
    )


def _annotation_localization_task(capture: Capture) -> Task:
    """A task whose answers are annotations of the Record and of a Signal, each with a span."""
    record = _acceleration_record(x=_pulses(_KNOCK, _SHAKE))
    [x] = record.sources[0].signals
    knock = record.annotate(Annotation("knock", span=TimePoint.seconds(3)))
    shake = x.annotate(Annotation("shake", span=TimeInterval.seconds(*_SHAKE)))
    return capture.add(
        TemporalLocalizationTask(
            inputs=[record], prompt="Locate the knock and the shake.", target_annotations=[knock, shake]
        )
    )


def _forecasting_task(capture: Capture) -> Task:
    """A task whose answer continues the ramp of the input, from 30 s to 60 s."""
    future_x = Signal(
        spec=ACCELERATION,
        time_axis=RegularAxis.from_rate_hz(100, offset_us=30_000_000),
        name="x",
        data=(np.arange(3000, 6000) / 1000).astype(np.float32),
    )
    capture.dataset.add_record(Record(sources=[Source("Axivity AX3", signals=[future_x])]))
    return capture.add(ForecastingTask(inputs=[_wrist_record("x")], prompt="Forecast the next 30 s.", targets=future_x))


def _interval_forecasting_task(capture: Capture) -> Task:
    """A task whose scope holds three contractions, which it gives as annotations, and whose answer is the fourth."""
    contractions_s = [(1, 2), (4, 5), (7, 8), (10, 11)]
    grip = Signal(
        spec=TimeSeriesSpec(spec_type="force", name="Grip force", unit_value=ureg.newton),
        time_axis=RegularAxis.from_rate_hz(100),
        name="grip",
        data=(50 * _pulses(*contractions_s, duration_s=12)).astype(np.float32),
    )
    record = Record(sources=[Source("dynamometer", signals=[grip])])
    *past, future = [TimeInterval.seconds(*contraction) for contraction in contractions_s]
    return capture.add(
        ForecastingTask(
            inputs=[record],
            scope=TimeInterval.seconds(0, 10),
            prompt="When does the next contraction happen?",
            input_annotations=[record.annotate(Annotation("contraction", span=span)) for span in past],
            targets=future,
        )
    )


def _editing_task(capture: Capture) -> Task:
    ramp = np.arange(3000) / 1000
    edited = _acceleration_record(x=ramp[::-1])
    capture.dataset.add_record(edited)
    return capture.add(
        TSEditingTask(inputs=[_acceleration_record(x=ramp)], prompt="Reverse the recording in time.", targets=edited)
    )


def _generation_task(capture: Capture) -> Task:
    """A task without an input, whose answer is two Records."""
    ramp = np.arange(3000) / 1000
    records = [_acceleration_record(x=ramp), _acceleration_record(x=ramp[::-1])]
    for record in records:
        capture.dataset.add_record(record)
    return capture.add(
        TSGenerationTask(
            prompt=(
                "Generate two recordings of wrist acceleration in g, each 30 s long at 100 Hz. The first rises "
                "steadily from 0 g to 3 g, and the second falls steadily from 3 g to 0 g."
            ),
            targets=records,
        )
    )


def _correspondence_task(capture: Capture, *, match_signal: bool = False) -> Task:
    """Two channels to match with three candidates of two channels each.

    The second candidate has a selected annotation on its Record, and one on a Signal.
    """
    candidates = [_wrist_record("x", "y"), _wrist_record("y", "z"), _wrist_record("x", "z")]
    site = candidates[1].annotate(Annotation("site", value="clinic B"))
    [y, _] = candidates[1].sources[0].signals
    note = y.annotate(Annotation("note", value="loose strap"))
    for candidate in candidates:
        capture.dataset.add_record(candidate)
    return capture.add(
        TSCorrespondenceTask(
            inputs=[_wrist_record("y", "z")],
            prompt="Which candidate is from the same subject?",
            candidate_records=candidates,
            targets=y if match_signal else candidates[1],
            input_annotations=[site, note],
        )
    )


def _signal_correspondence_task(capture: Capture) -> Task:
    return _correspondence_task(capture, match_signal=True)


@dataclass(frozen=True)
class SnapshotCase:
    """A renderer with its settings, and the task to render with it."""

    renderer: PromptRenderer
    make_task: Callable[[Capture], Task]
    """Builds the task in the capture's dataset."""
    description: str
    """What the case shows, for a reviewer of the snapshot. It goes below the title of ``prompt.md``."""


TASK_TYPE_CASES: dict[str, tuple[Callable[[Capture], Task], str]] = {
    "scalar": (
        _scalar_task,
        "A scalar task without a prompt: the quantity and the unit form the question, and the reply holds only the value.",
    ),
    "prompted-scalar": (
        _prompted_scalar_task,
        "A scalar task with a prompt. Only the verbose renderer adds the quantity and the unit.",
    ),
    "localization": (
        _localization_task,
        "A localization task with a point on one of two channels and an interval on both as its answers.",
    ),
    "localization-without-events": (
        _localization_task_without_events,
        "An exhaustive localization task for a recording without an event.",
    ),
    "localization-in-steps": (
        _step_localization_task,
        "A localization task on a Signal that is indexed by step. The reply does not name the only channel.",
    ),
    "localization-by-annotation": (
        _annotation_localization_task,
        "A localization task whose answers are annotations, so the reply gives the name and the time of each.",
    ),
    "forecasting": (
        _forecasting_task,
        "A forecasting task with a Signal as its answer, which starts where the input ends.",
    ),
    "interval-forecasting": (
        _interval_forecasting_task,
        "A forecasting task that shows three contractions and asks for the time of the next one.",
    ),
    "editing": (
        _editing_task,
        "An editing task with a Record as its answer.",
    ),
    "generation": (
        _generation_task,
        "A generation task without an input. The answer is two Records.",
    ),
    "correspondence": (
        _correspondence_task,
        "A matching task with three candidates of two channels. The second has an annotation on its Record and one on a Signal.",
    ),
    "signal-correspondence": (
        _signal_correspondence_task,
        "The same matching task with one Signal of a candidate as its answer.",
    ),
}
"""Tasks of the types other than classification and answer, which both renderers show with their default settings."""


SNAPSHOT_CASES: dict[str, SnapshotCase] = {
    **{
        f"{renderer.type}/{name}": SnapshotCase(renderer, make_task, description=description)
        for renderer in (BasicPromptRenderer(), VerbosePromptRenderer())
        for name, (make_task, description) in TASK_TYPE_CASES.items()
    },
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


def test_annotated_record_snapshot(capture: Capture, update_prompt_snapshots: bool):
    record = _annotated_task(capture).inputs[0]
    assert_record_snapshot(record, SNAPSHOTS / "records/annotations", update=update_prompt_snapshots)


def test_nested_record_snapshot(capture: Capture, update_prompt_snapshots: bool):
    wrist = Source(
        "wrist", sources=[Source("accelerometer", signals=[Capture.acceleration("y"), Capture.acceleration("x")])]
    )
    record = Record(sources=[wrist])
    capture.dataset.add_record(record)
    assert_record_snapshot(record, SNAPSHOTS / "records/nested", update=update_prompt_snapshots)


def test_ordinal_record_snapshot(capture: Capture, update_prompt_snapshots: bool):
    steps = _step_count(OrdinalAxis(), counts=[0, 0, 12, 15, 11, 0, 0, 9, 0])
    record = Record(sources=[Source("pedometer", signals=[steps])])
    capture.dataset.add_record(record)
    assert_record_snapshot(record, SNAPSHOTS / "records/ordinal", update=update_prompt_snapshots)
