from _prompt_capture import Capture
import pytest

from timenet.dataset import Record, Source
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
    ForecastingTask,
    LocalizationMode,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    TSCorrespondenceTask,
    TSEditingTask,
    TSGenerationTask,
)


@pytest.fixture(params=[BasicPromptRenderer(), VerbosePromptRenderer()])
def renderer(request):
    return request.param


def _input_texts(task: Task, renderer: PromptRenderer) -> list[str]:
    return [part.text for part in render(task, renderer).input if isinstance(part, TextPart)]


@pytest.mark.parametrize("kind", [TSEditingTask, TSGenerationTask])
def test_a_span_is_no_answer_in_a_task_that_returns_signals(capture: Capture, kind):
    task = capture.add(kind(inputs=(capture.record,), targets=(TimeInterval.seconds(10, 20),)))
    with pytest.raises(TimeFValidationError, match="a span is an answer only in"):
        render(task, BasicPromptRenderer())


def test_a_sparse_localization_task_without_a_target_has_no_answer(capture: Capture):
    task = capture.add(TemporalLocalizationTask(inputs=(capture.record,), targets=(), mode=LocalizationMode.SPARSE))
    with pytest.raises(TimeFValidationError, match="sparse localization task without a target"):
        render(task, BasicPromptRenderer())


def test_the_localization_input_does_not_tell_whether_there_is_an_event(capture: Capture, renderer):
    def localize(targets, mode):
        task = TemporalLocalizationTask(inputs=(capture.record,), prompt="Find the steps.", targets=targets, mode=mode)
        return _input_texts(capture.add(task), renderer)

    step = (TimePoint.seconds(5),)
    without_event = localize((), LocalizationMode.EXHAUSTIVE)
    assert without_event == localize(step, LocalizationMode.EXHAUSTIVE) == localize(step, LocalizationMode.SPARSE)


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
