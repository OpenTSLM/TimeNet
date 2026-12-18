from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Source
from timenet.errors import TimeFValidationError
from timenet.prompts import BasicPromptRenderer, SignalPart, TextPart, VerbosePromptRenderer, render
from timenet.types import (
    Annotation,
    ForecastingTask,
    ScalarPredictionTask,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    TSCorrespondenceTask,
    TSEditingTask,
)


@pytest.fixture(params=[BasicPromptRenderer(), VerbosePromptRenderer()])
def renderer(request):
    return request.param


def test_quantity_and_unit_are_visible_but_values_are_held_out(capture: Capture, renderer):
    task = capture.add(
        ScalarPredictionTask(inputs=(capture.record,), target_name="speed", unit="m/s", targets=(7.25, 4.75))
    )
    prompt = render(task, renderer)
    text = "\n".join(part.text for part in prompt.input if isinstance(part, TextPart))
    assert "speed" in text and "m/s" in text
    assert "7.25" not in text
    assert prompt.target == (TextPart("7.25\n4.75"),)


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
    assert render(task, renderer).target == (TextPart("x: 1.234567 s\n[2, 4) s"),)


@pytest.mark.parametrize("kind", [ForecastingTask, TSEditingTask])
def test_output_signal_is_stripped_and_kept_in_reply_order(capture: Capture, renderer, kind):
    history = Record(sources=(Source("history", signals=(capture.acceleration("z"),)),))
    task = capture.add(kind(inputs=(history,), targets=(capture.y, capture.x)))
    prompt = render(task, renderer)
    assert [p.signal.name for p in prompt.input if isinstance(p, SignalPart)] == ["z"]
    signals = [p.signal for p in prompt.target if isinstance(p, SignalPart)]
    assert [s.name for s in signals] == ["y", "x"]
    assert not signals[1].metadata and not signals[1].annotations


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
