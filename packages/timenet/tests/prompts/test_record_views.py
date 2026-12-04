import dataclasses

from _prompt_capture import Capture
import numpy as np
import pint
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, OrdinalAxis, RegularAxis
from timenet.errors import TimeFValidationError
from timenet.prompts import views
from timenet.prompts.views import AnnotationView, RecordView, TimeIntervalView, TimePointView, build_record_view
from timenet.types import (
    Annotation,
    Label,
    StepInterval,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    ureg,
)


def record_view(capture: Capture, *, scope=None, annotations=None) -> RecordView:
    """The view of the fixture's Record, with the task's scope and selected annotations unless given."""
    return build_record_view(
        capture.record,
        capture.task.scope if scope is None else scope,
        capture.task.input_annotations if annotations is None else annotations,
    )


def test_record_view_of_a_scoped_record(capture: Capture):
    record = record_view(capture)

    [source] = record.sources
    assert source.name == "Axivity AX3"
    assert [signal.name for signal in source.signals] == ["x", "y", "z"]
    x = source.signals[0]
    assert (x.sampling_rate_hz, x.n_values) == (100, 1000)
    assert x.annotations == (AnnotationView(key="axis_note", value="x points along the forearm"),)
    assert source.annotations == (AnnotationView(key="placement", value="dominant wrist"),)
    # The dataset's "instructions" annotation is selected too, but the Record does not hold it.
    assert record.annotations == (AnnotationView(key="age_band", value="38-52"),)


def test_record_view_holds_only_plain_values_and_frozen_core_types(capture: Capture):
    def walk(value: object) -> None:
        # Frozen core types that hold no provenance: time axes, specs and labels.
        if isinstance(value, RegularAxis | IrregularAxis | OrdinalAxis | TimeSeriesSpec | Label):
            return
        # A Signal's values in the scope, stripped of annotations and metadata.
        if isinstance(value, Signal):
            assert (value.annotations, value.metadata) == ((), {})
            return
        if dataclasses.is_dataclass(value):
            assert type(value).__module__ == views.__name__
            for field in dataclasses.fields(value):
                walk(getattr(value, field.name))
        elif isinstance(value, tuple | list):
            for item in value:
                walk(item)
        else:
            assert value is None or isinstance(value, str | int | float | bool | pint.Unit)

    spike = capture.x.annotate(Annotation("spike", span=TimeInterval.seconds(11, 12)))
    walk(record_view(capture, annotations=[*capture.task.input_annotations, spike]))


def test_scoped_signal_is_a_stripped_copy(capture: Capture):
    scoped_signal = record_view(capture).signals[0].scoped_signal

    assert scoped_signal.metadata == {}
    assert scoped_signal.span_us == (10_000_000, 20_000_000)
    np.testing.assert_array_equal(scoped_signal.to_numpy(), capture.x.to_numpy()[1000:2000])


def test_irregular_scoped_data_keeps_its_recording_times():
    heart_rate = TimeSeriesSpec(spec_type="heart_rate", name="Heart rate", unit_value=None)
    signal = Signal.from_irregular(
        [60.0, 61.0, 62.0, 63.0],
        time_offsets_us=[5_000_000, 5_500_000, 7_000_000, 12_000_000],
        spec=heart_rate,
        name="hr",
    )
    record = Record(sources=[Source("watch", signals=[signal])])

    [signal_view] = build_record_view(record, TimeInterval.seconds(5, 10), []).signals

    assert signal_view.sampling_rate_hz is None
    assert signal_view.span == TimeIntervalView(start_us=5_000_000, end_us=7_000_001)
    np.testing.assert_array_equal(signal_view.scoped_signal.time_offsets_us(), [5_000_000, 5_500_000, 7_000_000])
    np.testing.assert_array_equal(signal_view.scoped_signal.to_numpy(), [60.0, 61.0, 62.0])


def test_scope_on_one_signal(capture: Capture):
    record = record_view(capture, scope=TimeInterval.seconds(10, 20, time_series=(capture.y,)))

    assert [signal.name for signal in record.signals] == ["y"]
    assert record.signals[0].span == TimeIntervalView(start_us=10_000_000, end_us=20_000_000)
    # The annotation on x, which is not in the scope, goes to the Record.
    assert [item.key for item in record.annotations] == ["axis_note", "age_band"]
    assert [item.key for item in record.sources[0].annotations] == ["placement"]


def with_steps(capture: Capture) -> tuple[Record, Signal]:
    """A Record with a timed Signal and an ordinal Signal of 10 steps."""
    steps = Signal.from_values(
        list(range(10)),
        spec=TimeSeriesSpec(spec_type="step_count", name="Steps", unit_value=None),
        name="steps",
        time_axis=OrdinalAxis(),
    )
    return Record(sources=[Source("watch", signals=[capture.acceleration("x"), steps])]), steps


def test_time_scope_leaves_out_ordinal_signals(capture: Capture):
    record, _ = with_steps(capture)

    record_view = build_record_view(record, TimeInterval.seconds(10, 20), [])

    assert [signal.name for signal in record_view.signals] == ["x"]


def test_step_scope_on_an_ordinal_signal(capture: Capture):
    record, steps = with_steps(capture)

    [signal_view] = build_record_view(record, StepInterval(time_series=steps, start=2, stop=5), []).signals

    assert (signal_view.name, signal_view.n_values) == ("steps", 3)


def test_nested_sources(capture: Capture):
    child = Source("child", signals=[capture.acceleration("a")])
    note = child.annotate(Annotation("note", value="on the ankle"))
    record = Record(sources=[Source("parent", sources=[child], signals=[capture.acceleration("b")])])

    view = build_record_view(record, None, [note])

    assert [source.name for source in view.sources] == ["parent"]
    [child_view] = view.sources[0].child_sources
    assert child_view.name == "child"
    assert [signal.name for signal in view.signals] == ["b", "a"]
    assert child_view.annotations == (AnnotationView(key="note", value="on the ankle"),)
    assert view.annotations == ()


def test_a_source_without_own_signals_keeps_its_annotations(capture: Capture):
    sources = []
    placements = []
    for side in ("right wrist", "left wrist"):
        parent = Source(side, sources=[Source("accelerometer", signals=[capture.acceleration("x")])])
        placements.append(parent.annotate(Annotation("placement", value=side)))
        sources.append(parent)

    record = build_record_view(Record(sources=sources), None, placements)

    assert [
        (source.name, source.signals, [item.value for item in source.annotations]) for source in record.sources
    ] == [
        ("left wrist", (), ["left wrist"]),
        ("right wrist", (), ["right wrist"]),
    ]
    assert [[child.name for child in source.child_sources] for source in record.sources] == [
        ["accelerometer"],
        ["accelerometer"],
    ]
    assert len(record.signals) == 2
    assert record.annotations == ()


def test_annotation_view_keeps_the_value_fields_but_not_the_provenance(capture: Capture):
    weight = capture.record.annotate(
        Annotation(
            "weight",
            value=70.5,
            unit="kilogram",
            description="Body weight.",
            source="scale",
            metadata={"method": "measured"},
            confidence=0.9,
        )
    )
    steps = capture.record.annotate(Annotation("steps", value=["sit down", "stand up"]))

    items = record_view(capture, annotations=[weight, steps]).annotations

    assert items == (
        AnnotationView(key="weight", value=70.5, unit=ureg.kilogram, description="Body weight."),
        AnnotationView(key="steps", value=("sit down", "stand up")),
    )


def test_span_is_cut_to_the_scope(capture: Capture):
    spike = capture.x.annotate(Annotation("spike", value="big", span=TimeInterval.seconds(11, 12)))
    stimulus = capture.x.annotate(Annotation("stimulus", span=TimePoint.seconds(15)))
    walk = capture.x.annotate(Annotation("walk", span=TimeInterval.seconds(5, 25)))

    x = record_view(capture, annotations=[spike, stimulus, walk]).signals[0]

    assert [(item.key, item.span) for item in x.annotations] == [
        ("spike", TimeIntervalView(start_us=11_000_000, end_us=12_000_000)),
        ("stimulus", TimePointView(at_us=15_000_000)),
        ("walk", TimeIntervalView(start_us=10_000_000, end_us=20_000_000)),
    ]


def test_without_a_scope_times_stay_on_the_record_timeline(capture: Capture):
    signal = Signal(
        spec=capture.acceleration("x").spec,
        time_axis=RegularAxis.from_rate_hz(100, offset_us=100_000_000),
        name="x",
        data=np.zeros(10, dtype=np.float32),
    )
    event = signal.annotate(Annotation("event", span=TimePoint.seconds(100.05)))

    [signal_view] = build_record_view(Record(sources=[Source("device", signals=[signal])]), None, [event]).signals

    assert signal_view.span == TimeIntervalView(start_us=100_000_000, end_us=100_100_000)
    assert signal_view.annotations[0].span == TimePointView(at_us=100_050_000)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        pytest.param({"scope": TimePoint.seconds(1)}, "point", id="point-scope"),
        pytest.param(
            {"annotations": lambda c: [c.record.annotate(Annotation("note", value="  "))]},
            "blank",
            id="blank-annotation",
        ),
        pytest.param(
            {"annotations": lambda c: [c.x.annotate(Annotation("stimulus", span=TimePoint.seconds(25)))]},
            "outside the task's scope",
            id="annotation-after-the-scope",
        ),
        pytest.param(
            {"annotations": lambda c: [c.x.annotate(Annotation("rest", span=TimeInterval.seconds(0, 10)))]},
            "outside the task's scope",
            id="annotation-ends-at-the-scope-start",
        ),
        pytest.param(
            {"scope": lambda c: TimeInterval.seconds(100, 110, time_series=(c.y,))},
            "no value in the scope",
            id="named-signal-outside",
        ),
    ],
)
def test_record_view_rejects(capture: Capture, change, message):
    arguments = {key: value(capture) if callable(value) else value for key, value in change.items()}

    with pytest.raises(TimeFValidationError, match=message):
        record_view(capture, **arguments)
