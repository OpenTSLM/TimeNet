from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import (
    BasicPromptRenderer,
    PromptRenderer,
    SignalPart,
    TextPart,
    VerbosePromptRenderer,
    render,
)
from timenet.types import (
    Annotation,
    ForecastingTask,
    ScalarPredictionTask,
    StepInterval,
    StepPoint,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    TSCorrespondenceTask,
    TSEditingTask,
    TSGenerationTask,
)


@pytest.fixture(params=[BasicPromptRenderer(), VerbosePromptRenderer()])
def renderer(request):
    return request.param


def _input_texts(task: Task, renderer: PromptRenderer) -> list[str]:
    return [part.text for part in render(task, renderer).input if isinstance(part, TextPart)]


def test_quantity_and_unit_are_visible_but_values_are_held_out(capture: Capture, renderer):
    task = capture.add(
        ScalarPredictionTask(inputs=(capture.record,), target_name="speed", unit="m/s", targets=(7.25, 4.75))
    )
    prompt = render(task, renderer)
    text = "\n".join(part.text for part in prompt.input if isinstance(part, TextPart))
    assert "speed" in text and "m/s" in text
    assert "7.25" not in text
    assert prompt.target == (TextPart("7.25\n4.75"),)


def test_only_the_verbose_renderer_adds_the_quantity_to_the_prompt_of_a_scalar_task(capture: Capture):
    task = capture.add(
        ScalarPredictionTask(
            inputs=(capture.record,),
            prompt="Report the mean rate.",
            targets=60.0,
            unit="bpm",
            target_name="mean_rate",
        )
    )
    assert _input_texts(task, BasicPromptRenderer())[-1] == "Report the mean rate."
    assert _input_texts(task, VerbosePromptRenderer())[-1] == "Predict mean_rate (bpm).\nReport the mean rate."


def test_event_times_keep_channel_precision_and_interval_bounds(capture: Capture, renderer):
    task = capture.add(
        TemporalLocalizationTask(
            inputs=(capture.record,),
            targets=(
                TimePoint.micros(1234567, time_series=(capture.x,)),
                TimeInterval.seconds(2, 4),
            ),
        )
    )
    assert render(task, renderer).target == (TextPart("x: at 1.234567 s\n2-4 s"),)


def test_event_positions_of_an_ordinal_signal_are_given_in_steps(capture: Capture, renderer):
    count = Signal.from_values(
        list(range(10)),
        spec=TimeSeriesSpec(spec_type="step_count", name="Steps", unit_value=None),
        name="count",
        time_axis=OrdinalAxis(),
    )
    record = Record(sources=(Source("pedometer", signals=(count,)),))
    task = capture.add(
        TemporalLocalizationTask(
            inputs=(record,),
            targets=(StepPoint(time_series=count, start=5), StepInterval(time_series=count, start=2, stop=7)),
        )
    )
    assert render(task, renderer).target == (TextPart("count: at step 5\ncount: steps 2-7"),)


def test_a_span_is_an_answer_only_in_a_localization_task(capture: Capture):
    task = capture.add(
        ForecastingTask(
            inputs=(capture.record,), scope=TimeInterval.seconds(0, 10), targets=(TimeInterval.seconds(10, 20),)
        )
    )
    with pytest.raises(TimeFValidationError, match="a span is an answer only in a TemporalLocalizationTask"):
        render(task, BasicPromptRenderer())


@pytest.mark.parametrize("kind", [ForecastingTask, TSEditingTask])
def test_output_signal_is_stripped_and_kept_in_reply_order(capture: Capture, renderer, kind):
    history = Record(sources=(Source("history", signals=(capture.acceleration("z"),)),))
    task = capture.add(kind(inputs=(history,), targets=(capture.y, capture.x)))
    prompt = render(task, renderer)
    assert [p.signal.name for p in prompt.input if isinstance(p, SignalPart)] == ["z"]
    signals = [p.signal for p in prompt.target if isinstance(p, SignalPart)]
    assert [s.name for s in signals] == ["y", "x"]
    assert not signals[1].metadata and not signals[1].annotations


def test_verbose_reply_counts_only_the_records_in_the_record_number(capture: Capture):
    answer = Record(sources=(Source("answer", signals=(capture.acceleration("z"),)),))
    capture.dataset.add_record(answer)
    task = capture.add(TSGenerationTask(prompt="Generate.", targets=(capture.x, answer)))
    texts = [part.text for part in render(task, VerbosePromptRenderer()).target if isinstance(part, TextPart)]
    assert texts == ["Record 1:\n  Source: answer"]


def test_candidate_order_is_independent_of_the_match(capture: Capture, renderer):
    query = Record(sources=(Source("query", signals=(capture.acceleration("z"),)),))
    other = Record(sources=(Source("other", signals=(capture.acceleration("y"),)),))
    capture.dataset.add_record(other)

    def match(answer):
        task = capture.add(
            TSCorrespondenceTask(inputs=(query,), candidate_records=(other, capture.record), targets=(answer,))
        )
        return render(task, renderer)

    first, second = match(other), match(capture.record)
    assert first.target == (TextPart("Candidate 1"),)
    assert second.target == (TextPart("Candidate 2"),)
    assert match(capture.x).target == (TextPart("Candidate 2, channel x"),)
    for result in (first, second):
        assert [p.signal.name for p in result.input if isinstance(p, SignalPart)] == ["z", "y", "x", "y", "z"]
    assert [p.text for p in first.input if isinstance(p, TextPart)] == [
        p.text for p in second.input if isinstance(p, TextPart)
    ]


def test_selected_annotation_of_a_candidate_is_shown_with_the_candidate(capture: Capture, renderer):
    other = Record(sources=(Source("other", signals=(capture.acceleration("y"),)),))
    site = other.annotate(Annotation("site", value="clinic B"))
    capture.dataset.add_record(other)
    task = capture.add(
        TSCorrespondenceTask(
            inputs=(capture.record,), candidate_records=(other,), targets=(other,), input_annotations=(site,)
        )
    )
    text = "\n".join(_input_texts(task, renderer))
    assert "Context:" not in text
    assert text.index("Candidate 1") < text.index("site: clinic B")


def test_basic_renderer_names_each_candidate_after_its_signals(capture: Capture):
    other = Record(sources=(Source("other", signals=(capture.acceleration("z"),)),))
    capture.dataset.add_record(other)
    task = capture.add(
        TSCorrespondenceTask(inputs=(capture.record,), candidate_records=(other, capture.record), targets=(other,))
    )
    parts = render(task, BasicPromptRenderer()).input
    layout = [part.signal.name if isinstance(part, SignalPart) else part.text for part in parts]
    assert layout == ["x", "y", "z", "z", "Candidate 1", "x", "y", "z", "Candidate 2"]


def test_candidate_listed_twice_has_no_single_number(capture: Capture):
    task = capture.add(
        TSCorrespondenceTask(
            inputs=(capture.record,), candidate_records=(capture.record, capture.record), targets=(capture.record,)
        )
    )
    with pytest.raises(TimeFValidationError, match="duplicate candidate"):
        render(task, BasicPromptRenderer())


def test_matched_signal_needs_a_name_of_its_own_in_its_candidate(capture: Capture):
    left, right = capture.acceleration("x"), capture.acceleration("x")
    candidate = Record(sources=(Source("left", signals=(left,)), Source("right", signals=(right,))))
    capture.dataset.add_record(candidate)
    task = capture.add(TSCorrespondenceTask(inputs=(capture.record,), candidate_records=(candidate,), targets=(right,)))
    with pytest.raises(TimeFValidationError, match="more than one Signal named 'x'"):
        render(task, BasicPromptRenderer())


def test_dataset_wide_match_needs_a_pool_before_rendering(capture: Capture):
    task = capture.add(TSCorrespondenceTask(prompt="Find the recording.", targets=(capture.record,)))
    with pytest.raises(TimeFValidationError, match="explicit candidate"):
        render(task, VerbosePromptRenderer())


def test_event_annotations_keep_their_names_and_times_in_the_reply(capture: Capture, renderer):
    onset = capture.record.annotate(Annotation("onset", span=TimePoint.seconds(1.5)))
    noise = capture.x.annotate(Annotation("noise", span=TimeInterval.seconds(3, 4)))
    task = capture.add(TemporalLocalizationTask(inputs=(capture.record,), target_annotations=(onset, noise)))
    prompt = render(task, renderer)
    assert prompt.target == (TextPart("onset (at 1.5 s)\nnoise (3-4 s)"),)
    assert "onset" not in str(prompt.input) and "noise" not in str(prompt.input)
