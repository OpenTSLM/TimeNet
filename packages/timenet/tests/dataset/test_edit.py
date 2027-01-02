"""Copy-on-write edits: remove_records and remove_signals validate-and-cascade, and the edit_version round trip."""

import re

import duckdb
import numpy as np
import pyarrow as pa
import pytest

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.dataset.axis import IrregularAxis
from timenet.dataset.edit import edit_version, keep_tasks, mask_outside_task_scopes, remove_records, remove_signals
from timenet.errors import TimeFEditError
from timenet.manifest import Manifest
from timenet.prompts import VerbosePromptRenderer, render
from timenet.prompts.render import SignalPart, TextPart
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import make_dataset
from timenet.types import (
    Annotation,
    AnswerTask,
    DatasetMetadata,
    ForecastingTask,
    License,
    MissingReason,
    MissingValues,
    StepInterval,
    TemporalLocalizationTask,
    TimeInterval,
    TimePoint,
    TimeSeriesSpec,
    TSCorrespondenceTask,
    TSEditingTask,
    Version,
    ureg,
)
from timenet.writer import TimeFWriter


def test_remove_records_preserves_dataset_annotations_and_their_refs():
    # A dataset annotation and a task reference to its occurrence survive an unrelated record removal.
    dataset = make_dataset()
    options = dataset.annotate(Annotation(key="answer_options", value=["yes", "no"]))
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    answer.input_annotations = (*answer.input_annotations, options)

    edited = remove_records(dataset, [dataset.records[2].id], cascade=True)

    assert list(edited.annotations) == [options]
    kept = next(task for task in edited.tasks if task.id == answer.id)
    assert options in kept.input_annotations


def _base(tmp_path, dataset=None):
    dataset = make_dataset() if dataset is None else dataset
    dataset.derive_schema()
    with TimeFWriter(tmp_path / "base", dataset) as writer:
        writer.write()
    meta = dataset.metadata
    return tmp_path / "base" / meta.dataset_id / str(meta.dataset_version)


def _answer_reads_context_via_additional_input():
    """Rewire the answer task to reach its context annotation only through an additional input record.

    Still a valid dataset — the annotation sits on a record the task is attached to — so it writes and
    reads back fine. Removing the additional input record is what strands the reference.
    """
    dataset = make_dataset()
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    (record,) = answer.inputs
    (shared_annotation,) = answer.input_annotations
    context_record = dataset.records[1]
    context_annotation = next(
        annotation for annotation in context_record.annotations if annotation == shared_annotation
    )
    answer.inputs = (record, context_record)
    record.annotations = tuple(annotation for annotation in record.annotations if annotation != shared_annotation)
    answer.input_annotations = (context_annotation,)
    return dataset


# ---- in-memory transform ----------------------------------------------------------------------


def test_remove_leaf_record():
    dataset = make_dataset()
    dataset.derive_schema()
    removed_record = dataset.records[1]
    retained_records = (dataset.records[0], dataset.records[2])
    expected_task_ids = {task.id for task in dataset.tasks}
    assert not dataset.tasks_for(removed_record), "the removed record must have no tasks"
    edited = remove_records(dataset, [removed_record.id])
    assert {record.id for record in edited.records} == {record.id for record in retained_records}
    assert {task.id for task in edited.tasks} == expected_task_ids


def test_remove_unknown_record_raises():
    dataset = make_dataset()
    dataset.derive_schema()
    with pytest.raises(TimeFEditError, match="unknown record ids"):
        remove_records(dataset, [999])


def test_remove_record_with_task_rejects_without_cascade():
    dataset = make_dataset()
    dataset.derive_schema()
    with pytest.raises(TimeFEditError, match="cascade=True"):
        remove_records(dataset, [dataset.records[0].id])


def test_remove_record_cascades_dependent_tasks():
    dataset = make_dataset()
    dataset.derive_schema()
    removed_record = dataset.records[0]
    retained_records = dataset.records[1:]
    independent_record = dataset.records[2]
    surviving_task = next(task for task in dataset.tasks if task.inputs == (independent_record,))
    edited = remove_records(dataset, [removed_record.id], cascade=True)
    assert {record.id for record in edited.records} == {record.id for record in retained_records}
    assert {task.id for task in edited.tasks} == {surviving_task.id}


def test_shared_annotation_survives_on_remaining_record():
    dataset = make_dataset()
    dataset.derive_schema()
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    (removed_record,) = answer.inputs
    (shared_annotation,) = answer.input_annotations
    retained_record = dataset.records[1]
    edited = remove_records(dataset, [removed_record.id], cascade=True)
    restored_record = next(record for record in edited.records if record.id == retained_record.id)
    assert shared_annotation in restored_record.annotations


def test_input_annotation_refs_are_stripped_when_unreachable():
    # Dropping the additional input record strands the task's context annotation. It is not the answer,
    # so the task survives with the reference pruned instead of being rejected.
    dataset = _answer_reads_context_via_additional_input()
    dataset.derive_schema()
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    kept_record, removed_record = answer.inputs
    edited = remove_records(dataset, [removed_record.id])
    rebuilt = next(task for task in edited.tasks if task.id == answer.id)
    assert [record.id for record in rebuilt.inputs] == [kept_record.id]
    assert rebuilt.input_annotations == ()


def test_input_annotation_refs_survive_a_reachable_removal():
    # The context annotation stays on the task's input, so removing another record leaves it intact.
    dataset = make_dataset()
    dataset.derive_schema()
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    (context_annotation,) = answer.input_annotations
    edited = remove_records(dataset, [dataset.records[1].id])
    rebuilt = next(task for task in edited.tasks if task.id == answer.id)
    assert rebuilt.input_annotations == (context_annotation,)


def test_a_task_that_references_no_annotation_references_none_after_an_edit():
    # The input of the task holds annotations, but the task references none of them.
    dataset = make_dataset()
    dataset.derive_schema()
    record = dataset.records[0]
    plain = next(
        task
        for task in dataset.tasks
        if task.inputs == (record,) and not task.input_annotations and not task.target_annotations
    )
    assert list(record.walk_annotations())
    edited = remove_records(dataset, [dataset.records[1].id])
    rebuilt = next(task for task in edited.tasks if task.id == plain.id)
    assert (rebuilt.input_annotations, rebuilt.target_annotations) == ((), ())


def test_target_annotation_refs_are_required():
    # The localization task stores its answer as an annotation occurrence on its input record.
    # Adding another input means dropping the original no longer costs it every record, but it does cost
    # it the answer, so the edit is rejected rather than silently rewriting the ground truth.
    dataset = make_dataset()
    localize = next(task for task in dataset.tasks if isinstance(task, TemporalLocalizationTask))
    (removed_record,) = localize.inputs
    retained_record = dataset.records[2]
    target_annotation = next(annotation for annotation in removed_record.annotations if annotation.span is not None)
    localize.inputs = (removed_record, retained_record)
    localize.targets = None
    localize.target_annotations = (target_annotation,)
    dataset.derive_schema()

    with pytest.raises(TimeFEditError, match=rf"dangle tasks \[[^\]]*\b{localize.id}\b"):
        remove_records(dataset, [removed_record.id])

    edited = remove_records(dataset, [removed_record.id], cascade=True)
    assert localize.id not in {task.id for task in edited.tasks}


def test_edited_version_has_no_dangling_annotation_refs(tmp_path):
    # The end-to-end guarantee: whatever a committed edit contains, every annotation a task names is
    # resolvable from the records that task is attached to. Removing the context record previously
    # wrote the dangling reference straight into the new version.
    dataset = _answer_reads_context_via_additional_input()
    answer = next(task for task in dataset.tasks if isinstance(task, AnswerTask))
    context_record = answer.inputs[1]
    base = _base(tmp_path, dataset)
    out = edit_version(base, dataset_version=Version(1, 0, 1), remove_record_ids=[context_record.id])
    with TimeFReader(open_local_version(out)) as reader:
        restored = reader.read()

    by_record = {record.id: {id(annotation) for annotation in record.annotations} for record in restored.records}
    for task in restored.tasks:
        reachable = set().union(*(by_record[record.id] for record in task.inputs))
        named = (*task.input_annotations, *task.target_annotations)
        assert not [annotation for annotation in named if id(annotation) not in reachable]


def test_target_and_candidate_records_are_required_whatever_the_task_type():
    dataset = make_dataset()
    edited_record = dataset.records[1]
    candidate_record = dataset.records[2]
    edit_task = dataset.add_task(
        task=TSEditingTask(
            inputs=(dataset.records[0],),
            prompt="Denoise it.",
            targets=(edited_record,),
        )
    )
    correspondence_task = dataset.add_task(
        task=TSCorrespondenceTask(
            inputs=(dataset.records[0],),
            prompt="Which trace matches?",
            candidate_records=(edited_record, candidate_record),
            targets=(candidate_record,),
        )
    )
    dataset.derive_schema()
    with pytest.raises(TimeFEditError, match=rf"dangle tasks \[[^\]]*\b{edit_task.id}\b"):
        remove_records(dataset, [edited_record.id])
    with pytest.raises(TimeFEditError, match=rf"dangle tasks \[[^\]]*\b{correspondence_task.id}\b"):
        remove_records(dataset, [candidate_record.id])


_REF_SPEC = TimeSeriesSpec(spec_type="sine", name="Sine", unit_value=ureg.dimensionless)


def _noted(*names):
    """Return a dataset of one Record per name, each with one Signal and a ``note`` annotation of its name."""
    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="test/pair", dataset_version=Version(1, 0, 0), name="pair", description="d", license=License.MIT
        )
    )
    for name in names:
        signal = Signal.from_values(
            np.arange(16, dtype=np.float32), spec=_REF_SPEC, name=f"sig-{name}", time_axis=RegularAxis.from_rate_hz(16)
        )
        record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(signal,)),)))
        record.annotate(Annotation(key="note", value=name))
    return dataset


def _referencing_b(kind):
    """Return ``_noted("a", "b")`` with a task whose input is ``a`` and which references ``b`` by ``kind``."""
    dataset = _noted("a", "b")
    a, b = dataset.records
    tasks = {
        "candidate": lambda: TSCorrespondenceTask(inputs=(a,), candidate_records=(a, b), targets=(a,)),
        "record-target": lambda: TSEditingTask(inputs=(a,), targets=(b,)),
        "signal-target": lambda: TSEditingTask(inputs=(a,), targets=(b.signals[0],)),
        # An answer may lie only on a Record that the task references, so b is an input too, and a keeps
        # the task alive.
        "target-annotation": lambda: AnswerTask(inputs=(a, b), target_annotations=b.annotations),
        # A span may name only the Signals of inputs, so b is an input too, and a keeps the task alive.
        "span": lambda: AnswerTask(
            inputs=(a, b), targets=("x",), scope=TimeInterval.seconds(0.0, 0.5, time_series=b.signals)
        ),
    }
    task = dataset.add_task(task=tasks[kind]())
    return dataset, task


@pytest.mark.parametrize("kind", ["candidate", "record-target", "signal-target", "target-annotation", "span"])
def test_removing_a_record_invalidates_each_kind_of_reference_to_it(kind):
    dataset, task = _referencing_b(kind)
    b = dataset.records[1]
    with pytest.raises(TimeFEditError, match=re.escape(f"would dangle tasks [{task.id}]")):
        remove_records(dataset, [b.id])
    edited = remove_records(dataset, [b.id], cascade=True)
    assert edited.tasks == ()
    assert [record.id for record in edited.records] == [dataset.records[0].id]


def test_an_input_annotation_on_the_record_of_a_signal_target_stays_while_that_record_does():
    dataset = _noted("a", "b", "c")
    a, b, c = dataset.records
    # b holds the Signal target, so the task references b, though b is not one of its inputs.
    dataset.add_task(
        task=TSEditingTask(inputs=(a,), targets=(b.signals[0],), input_annotations=(*a.annotations, *b.annotations))
    )
    (task,) = remove_records(dataset, [c.id]).tasks
    assert [annotation.value for annotation in task.input_annotations] == ["a", "b"]
    # Removing b removes the Signal target too, so the task goes.
    assert remove_records(dataset, [b.id], cascade=True).tasks == ()


def test_an_edit_finds_the_record_of_each_signal_among_its_own_records():
    dataset = _noted("a", "b", "c")
    a, b, c = dataset.records
    dataset.add_task(task=TSEditingTask(inputs=(a,), targets=(c.signals[0],), input_annotations=c.annotations))
    edited = remove_records(dataset, [b.id])
    kept_a, kept_c = edited.records
    assert {signal_id: id(record) for signal_id, record in edited._records_by_signal_id.items()} == {
        a.signals[0].id: id(kept_a),
        c.signals[0].id: id(kept_c),
    }
    (task,) = edited.tasks
    assert [id(record) for record in edited._referenced_records(task)] == [id(kept_a), id(kept_c)]
    assert task.input_annotations == c.annotations


def _without_b(edit, dataset):
    """Return ``edit`` of a ``_noted`` dataset without its Record ``b``, or without the Signal of ``b``."""
    b = dataset.records[1]
    return edit(dataset, [b.id] if edit is remove_records else [b.signals[0].id])


def _by_rater(key, **fields):
    """Return an annotation whose metadata and occurrence metadata hold a nested dict."""
    return Annotation(key=key, metadata={"by": {"name": "a"}}, occurrence_metadata={"by": {"name": "a"}}, **fields)


def _change(metadata):
    """Change the nested dict of ``metadata`` and add a key, as any holder of the dict can."""
    nested = metadata["by"]
    assert isinstance(nested, dict)
    nested["name"] = "changed"
    metadata["added"] = True


def _annotated_a():
    """Return ``_noted("a", "b")`` with nested metadata and an annotation on ``a``, its Source, and its Signal.

    The dataset and a task hold an annotation too. Each annotation has nested metadata. The tasks
    reference the Signal of ``a`` as a target, in a scope, and in a span target, and they reference
    the annotations.
    """
    dataset = _noted("a", "b")
    a = dataset.records[0]
    (signal,) = a.signals
    a.annotations = ()
    for owner in (a, a.sources[0], signal):
        owner.metadata["by"] = {"name": "a"}
        owner.annotate(_by_rater("note", value="a"))
    dataset.annotate(_by_rater("release", value=1))
    tasks = dataset.add_tasks(
        tasks=[
            TSEditingTask(inputs=(a,), targets=(signal, "denoised")),
            AnswerTask(
                inputs=(a,),
                targets=("x",),
                scope=TimeInterval.seconds(0.0, 0.5, time_series=(signal,)),
                input_annotations=(*a.annotations, *dataset.annotations),
            ),
            TemporalLocalizationTask(inputs=(a,), targets=(TimeInterval.seconds(0.0, 0.5, time_series=(signal,)),)),
            AnswerTask(inputs=(a,), target_annotations=signal.annotations),
        ]
    )
    tasks[0].annotate(_by_rater("quality", value=1))
    return dataset


@pytest.mark.parametrize("edit", [remove_records, remove_signals])
def test_an_edit_holds_copies_with_metadata_of_their_own(edit):
    dataset = _annotated_a()
    a = dataset.records[0]
    edited = _without_b(edit, dataset)
    record = edited.records[0]
    holders = [record, record.sources[0], record.signals[0], edited, edited.tasks[0]]
    originals = [a, a.sources[0], a.signals[0], dataset, dataset.tasks[0]]
    for holder, original in zip(holders, originals, strict=True):
        assert holder is not original
        assert holder.annotations == original.annotations
        assert not {id(item) for item in holder.annotations} & {id(item) for item in original.annotations}
        for annotation in holder.annotations:
            _change(annotation.metadata)
            _change(annotation.occurrence_metadata)
    # The Signal copy has the ID of the original and reads its stored values.
    assert record.signals[0].id == a.signals[0].id
    assert record.signals[0]._values is a.signals[0]._values
    for holder in holders[:3]:
        _change(holder.metadata)
    unchanged = {"by": {"name": "a"}}
    assert [original.metadata for original in originals[:3]] == [unchanged] * 3
    annotations = [annotation for original in originals for annotation in original.annotations]
    assert [(item.metadata, item.occurrence_metadata) for item in annotations] == [(unchanged, unchanged)] * 5


@pytest.mark.parametrize("edit", [remove_records, remove_signals])
def test_the_tasks_of_an_edit_point_at_its_copies(edit):
    edited = _without_b(edit, _annotated_a())
    record = edited.records[0]
    (copy,) = record.signals
    # The Signal target, the scope, and the span target. Signals compare by identity.
    assert [signal for task in edited.tasks for signal in task.referenced_signals()] == [copy] * 3
    _, scoped, _, answered = edited.tasks
    referenced = (*scoped.input_annotations, *answered.target_annotations)
    expected = (*record.annotations, *edited.annotations, *copy.annotations)
    assert [id(item) for item in referenced] == [id(item) for item in expected]


# ---- copy-on-write version --------------------------------------------------------------------


def test_edit_version_round_trip(tmp_path):
    dataset = make_dataset()
    removed_record = dataset.records[1]
    retained_records = (dataset.records[0], dataset.records[2])
    base = _base(tmp_path, dataset)
    out = edit_version(base, dataset_version=Version(1, 0, 1), remove_record_ids=[removed_record.id])
    # The derived version is written next to its base, where readers find the base's payload files.
    assert out == base.parent / "1.0.1"

    with TimeFReader(open_local_version(out)) as reader:
        restored = reader.read()
    assert {record.id for record in restored.records} == {record.id for record in retained_records}

    manifest = Manifest.model_validate_json((out / "manifest.json").read_text())
    assert str(manifest.metadata.dataset_version) == "1.0.1"

    with duckdb.connect(str(out / "control.duckdb"), read_only=True) as connection:
        row = connection.execute("SELECT count(*) FROM records WHERE record_id = ?", [removed_record.id]).fetchone()
        assert row is not None
        assert row[0] == 0


def test_edit_version_same_version_rejected(tmp_path):
    dataset = make_dataset()
    base = _base(tmp_path, dataset)
    with pytest.raises(TimeFEditError, match="must differ"):
        edit_version(
            base,
            dataset_version=dataset.metadata.dataset_version,
            remove_record_ids=[dataset.records[1].id],
        )


# ---- removing Signals ---------------------------------------------------------------------------


def _signal(name, offset_s):
    """Return 16 values at 16 Hz, covering one second from ``offset_s``."""
    axis = RegularAxis.from_rate_hz(16, offset_us=offset_s * 1_000_000)
    return Signal.from_values(np.arange(16, dtype=np.float32), spec=_REF_SPEC, name=name, time_axis=axis)


def _signal_id(dataset, name):
    """Return the ID the dataset gave the Signal of this name."""
    return next(signal.id for record in dataset.records for signal in record.signals if signal.name == name)


def _two_leads(time_span=None):
    """Return a local dataset whose one Record holds ``sig-a`` (0 to 1 s) below ``monitor/leads``
    and ``sig-b`` (2 to 3 s) in ``monitor``, with annotations at 0.5 s and 2.5 s at every level, and
    one at 1.5 s on the Record."""
    dataset = _noted()
    signal_b = _signal("sig-b", 2)
    leads = Source(name="leads", signals=(_signal("sig-a", 0),))
    monitor = Source(name="monitor", signals=(signal_b,), sources=(leads,))
    record = dataset.add_record(record=Record(sources=(monitor,), time_span=time_span))
    record.add_annotations(
        [
            Annotation(key="age", value=64),
            Annotation(key="early", span=TimePoint.seconds(0.5)),
            Annotation(key="late", span=TimePoint.seconds(2.5)),
        ]
    )
    # No window places gap; the Record keeps it while it holds every Signal.
    record.annotate(Annotation(key="gap", span=TimePoint.seconds(1.5)))
    monitor.annotate(Annotation(key="src-early", span=TimePoint.seconds(0.5)))
    monitor.annotate(Annotation(key="src-late", span=TimePoint.seconds(2.5)))
    leads.annotate(Annotation(key="leads-early", span=TimePoint.seconds(0.5)))
    signal_b.annotate(Annotation(key="artifact", span=TimeInterval.seconds(2.0, 2.25)))
    return dataset


def _keys(annotated):
    return sorted(annotation.key for annotation in annotated.annotations)


def _annotation(annotated, key):
    return next(annotation for annotation in annotated.annotations if annotation.key == key)


@pytest.mark.filterwarnings("ignore::timenet.errors.SpanOutsideWindowWarning")
def test_remove_signals_drops_what_only_the_removed_signals_place():
    dataset = _two_leads()
    sig_a, sig_b = _signal_id(dataset, "sig-a"), _signal_id(dataset, "sig-b")
    edited = remove_signals(dataset, [sig_b])
    (record,) = edited.records
    (monitor,) = record.sources
    (leads,) = monitor.sources
    assert [signal.id for signal in record.signals] == [sig_a]
    assert (_keys(record), _keys(monitor), _keys(leads)) == (["age", "early"], ["src-early"], ["leads-early"])
    # Without any Signal, the Sources stay, with the annotations that need no Signal.
    emptied = remove_signals(edited, [sig_a])
    (record,) = emptied.records
    assert record.signals == ()
    assert [(source.name, _keys(source)) for source in record.walk_sources()] == [("monitor", []), ("leads", [])]
    assert _keys(record) == ["age"]
    # The session span of a Record places late, gap, and a task span without Signals. A Source has no session span.
    spanned = _two_leads(time_span=TimeInterval.seconds(0.0, 3.0))
    task = spanned.add_task(
        task=AnswerTask(inputs=spanned.records, targets=("x",), scope=TimeInterval.seconds(2.0, 2.5))
    )
    edited = remove_signals(spanned, [_signal_id(spanned, "sig-b")])
    (record,) = edited.records
    assert (_keys(record), _keys(record.sources[0])) == (["age", "early", "gap", "late"], ["src-early"])
    assert [kept.id for kept in edited.tasks] == [task.id]


@pytest.mark.filterwarnings("ignore::timenet.errors.SpanOutsideWindowWarning")
def test_remove_signals_rejects_or_cascades_the_tasks_that_reference_what_it_removes():
    dataset = _two_leads()
    (record,) = dataset.records
    signal_a, signal_b = (
        next(signal for signal in record.signals if signal.name == name) for name in ("sig-a", "sig-b")
    )
    context = AnswerTask(inputs=(record,), targets=("x",), input_annotations=(_annotation(record, "late"),))
    kept = AnswerTask(
        inputs=(record,),
        targets=("x",),
        input_annotations=(_annotation(record, "early"),),
        scope=TimeInterval.seconds(0.0, 0.5, time_series=(signal_a,)),
    )
    edit = TSEditingTask(inputs=(record,), targets=(signal_b, "denoised"))
    scoped = AnswerTask(inputs=(record,), targets=("x",), scope=TimeInterval.seconds(2.0, 2.5, time_series=(signal_b,)))
    located = TemporalLocalizationTask(inputs=(record,), target_annotations=(_annotation(signal_b, "artifact"),))
    # A span without Signals must lie where the kept Signals of the input place it, as an annotation must.
    early = TemporalLocalizationTask(inputs=(record,), targets=(TimeInterval.seconds(0.0, 0.5),))
    late = AnswerTask(inputs=(record,), targets=("x",), scope=TimeInterval.seconds(2.0, 2.5))
    dataset.add_tasks(
        tasks=[
            edit,
            AnswerTask(inputs=(record,), targets=("z",), from_tasks=(edit,)),
            scoped,
            located,
            context,
            AnswerTask(inputs=(record,), targets=("y",), from_tasks=(context,)),
            kept,
            early,
            late,
        ]
    )
    after_edit, derived = dataset.tasks[1], dataset.tasks[5]
    # The input annotation late is context, so only the other references invalidate a task.
    invalid = sorted([edit.id, scoped.id, located.id, late.id])
    with pytest.raises(
        TimeFEditError, match=re.escape(f"removing signals [{signal_b.id}] would dangle tasks {invalid}")
    ):
        remove_signals(dataset, [signal_b.id])
    edited = remove_signals(dataset, [signal_b.id], cascade=True)
    (record,) = edited.records
    assert [task.id for task in edited.tasks] == [context.id, derived.id, kept.id, early.id]
    # context and derived, then kept.
    assert edited.tasks[0].input_annotations == ()
    assert edited.tasks[1].from_tasks == (edited.tasks[0],)
    assert edited.tasks[2].inputs == (record,)
    assert edited.tasks[2].input_annotations[0] is _annotation(record, "early")
    assert len(dataset.tasks) == 9
    # Removing sig-a drops the task scoped to it and the span that only sig-a places.
    assert [task.id for task in remove_signals(dataset, [signal_a.id], cascade=True).tasks] == [
        task.id for task in (edit, after_edit, scoped, located, context, derived, late)
    ]
    # An input left without Signals invalidates every task.
    assert remove_signals(dataset, [signal_a.id, signal_b.id], cascade=True).tasks == ()


@pytest.mark.parametrize("edit", [remove_records, remove_signals, keep_tasks])
def test_edits_reject_a_string_of_ids_and_unknown_ids(edit):
    # A string names one ID per character, so it is refused even when it spells an ID.
    with pytest.raises(TimeFEditError, match="takes a collection of IDs, not the string '1'"):
        edit(_noted("a", "b"), "1")
    with pytest.raises(TimeFEditError, match=re.escape("ids: [999]")):
        edit(_noted("a", "b"), [999])


@pytest.mark.parametrize("edit", [remove_records, remove_signals, keep_tasks])
def test_edits_reject_a_dataset_that_streams_its_tasks(edit):
    dataset = _noted("a", "b")
    dataset.set_task_stream([AnswerTask], lambda: iter([AnswerTask(inputs=(dataset.records[0],), targets=("x",))]))
    with pytest.raises(TimeFEditError, match=re.escape("edits do not support a dataset with a task stream")):
        if edit is keep_tasks:
            keep_tasks(dataset, [])
        else:
            _without_b(edit, dataset)


# ---- keep_tasks -------------------------------------------------------------------------------


def test_keep_tasks_keeps_the_tasks_with_their_ids_and_only_their_records():
    dataset = make_dataset()
    first, *_, last = dataset.tasks

    kept = keep_tasks(dataset, [last.id, first.id])

    assert [task.id for task in kept.tasks] == [first.id, last.id]
    assert [record.id for record in kept.records] == [dataset.records[0].id, dataset.records[2].id]
    assert kept.tasks[0].inputs[0] is kept.records[0]


def test_keep_tasks_keeps_a_derived_task_with_its_parent():
    dataset = make_dataset()
    parent, derived = dataset.tasks[0], dataset.tasks[1]

    kept = keep_tasks(dataset, [parent.id, derived.id])

    assert kept.tasks[1].from_tasks == (kept.tasks[0],)


def test_keep_tasks_rejects_a_task_whose_parent_goes():
    dataset = make_dataset()
    derived = dataset.tasks[1]

    with pytest.raises(
        TimeFEditError, match=re.escape(f"task {derived.id} derives from tasks [{dataset.tasks[0].id}]")
    ):
        keep_tasks(dataset, [derived.id])


def test_keep_tasks_round_trips(tmp_path):
    base = _base(tmp_path)
    with TimeFReader(open_local_version(base)) as reader:
        dataset = reader.read()
        last = dataset.tasks[-1]
        kept = keep_tasks(dataset, [last.id])
        kept._metadata = kept.metadata.model_copy(update={"dataset_version": Version(1, 0, 1)})
        with TimeFWriter(tmp_path / "base", kept) as writer:
            writer.write()

    with TimeFReader(open_local_version(base.parent / "1.0.1")) as reader:
        restored = reader.read()
    assert [task.id for task in restored.tasks] == [last.id]
    assert [record.id for record in restored.records] == [dataset.records[2].id]


# ---- mask_outside_task_scopes --------------------------------------------------------------------

_REMOVED = MissingValues(reason=MissingReason.REDACTED, description="Removed from the fixture.")


def _present_values(signal):
    """Return the values that are not missing. The test Signals hold 0, 1, 2, ..., so each value is its step."""
    return [value for value in signal.to_arrow().to_pylist() if value is not None]


def _scoped(dataset, record, *scopes):
    """Add one answer task per scope on ``record``, and return the dataset."""
    dataset.add_tasks([AnswerTask(inputs=(record,), prompt="?", targets="x", scope=scope) for scope in scopes])
    return dataset


def test_mask_keeps_only_the_values_that_a_time_scope_covers():
    dataset = _noted("a")
    [record] = dataset.records
    # 16 values at 16 Hz: two windows far apart keep steps 4 to 7 and 12 to 15.
    _scoped(dataset, record, TimeInterval.seconds(0.25, 0.5), TimeInterval.seconds(0.75, 1.0))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    [signal] = masked.records[0].signals
    assert _present_values(signal) == [4, 5, 6, 7, 12, 13, 14, 15]
    assert signal.id == record.signals[0].id
    assert signal.spec.missing == _REMOVED
    assert [task.scope for task in masked.tasks] == [task.scope for task in dataset.tasks]
    assert masked.tasks[0].inputs[0] is masked.records[0]


def test_mask_keeps_only_the_steps_of_a_step_scope():
    dataset = _noted()
    steps = Signal.from_values(np.arange(8, dtype=np.float32), spec=_REF_SPEC, name="steps", time_axis=OrdinalAxis())
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(steps,)),)))
    _scoped(dataset, record, StepInterval(time_series=steps, start=3, stop=6))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert _present_values(masked.records[0].signals[0]) == [3, 4, 5]


def test_mask_keeps_the_record_of_a_task_without_a_scope_whole():
    dataset = _noted("a", "b")
    a, b = dataset.records
    _scoped(dataset, a, TimeInterval.seconds(0, 0.25))
    _scoped(dataset, b, None)

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert _present_values(masked.records[0].signals[0]) == [0, 1, 2, 3]
    assert _present_values(masked.records[1].signals[0]) == list(range(16))
    # One spec per spec type, so the whole Signal gets the reason too.
    assert masked.records[1].signals[0].spec.missing == _REMOVED


def test_mask_removes_every_value_of_a_signal_that_no_scope_selects():
    dataset = _noted()
    first, second = _signal("first", 0), _signal("second", 0)
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(first, second)),)))
    _scoped(dataset, record, TimeInterval(start_us=0, end_us=250_000, time_series=(first,)))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert [_present_values(signal) for signal in masked.records[0].signals] == [[0, 1, 2, 3], []]


def test_mask_removes_every_value_of_a_record_that_no_task_uses():
    dataset = _noted("a", "b")
    _scoped(dataset, dataset.records[0], None)

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert _present_values(masked.records[1].signals[0]) == []


def test_mask_keeps_a_span_target_outside_the_scope():
    # A forecast sees 0 to 0.5 s, and its ground truth lies at 0.5 to 0.75 s.
    dataset = _noted("a")
    [record] = dataset.records
    dataset.add_task(
        ForecastingTask(
            inputs=(record,), scope=TimeInterval.seconds(0, 0.5), targets=(TimeInterval.seconds(0.5, 0.75),)
        )
    )

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert _present_values(masked.records[0].signals[0]) == list(range(12))


def test_mask_keeps_a_signal_target_whole():
    dataset = _noted()
    first, second = _signal("first", 0), _signal("second", 0)
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(first, second)),)))
    scope = TimeInterval(start_us=0, end_us=250_000, time_series=(first,))
    dataset.add_task(TSEditingTask(inputs=(record,), scope=scope, targets=(second,)))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert [_present_values(signal) for signal in masked.records[0].signals] == [[0, 1, 2, 3], list(range(16))]


def test_mask_keeps_a_candidate_and_a_record_target_whole():
    dataset = _noted("a", "b", "c")
    a, b, _ = dataset.records
    # a is also a candidate and the target, so it stays whole although the scope is short.
    dataset.add_task(
        TSCorrespondenceTask(inputs=(a,), candidate_records=(a, b), targets=(a,), scope=TimeInterval.seconds(0, 0.25))
    )

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert [len(_present_values(record.signals[0])) for record in masked.records] == [16, 16, 0]


def test_mask_keeps_the_whole_dataset_for_a_correspondence_task_without_candidates():
    dataset = _noted("a", "b", "c")
    a, b, _ = dataset.records
    dataset.add_task(TSCorrespondenceTask(inputs=(a,), targets=(b,), scope=TimeInterval.seconds(0, 0.25)))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert [len(_present_values(record.signals[0])) for record in masked.records] == [16, 16, 16]


def test_mask_keeps_the_reason_of_a_spec_that_allows_missing_values():
    gap = MissingValues(reason=MissingReason.SENSOR_GAP)
    dataset = _noted()
    signal = Signal.from_values(
        [0.0, None, *range(2, 16)],
        spec=_REF_SPEC.model_copy(update={"missing": gap}),
        name="gappy",
        time_axis=RegularAxis.from_rate_hz(16),
    )
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(signal,)),)))
    _scoped(dataset, record, TimeInterval.seconds(0, 0.25))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    [masked_signal] = masked.records[0].signals
    assert (_present_values(masked_signal), masked_signal.spec.missing) == ([0, 2, 3], gap)


def test_mask_removes_the_uncovered_samples_of_an_irregular_signal_but_its_ends():
    dataset = _noted()
    offsets = [0, 100_000, 200_000, 300_000, 400_000, 500_000]
    signal = Signal.from_irregular(np.arange(6, dtype=np.float32), time_offsets_us=offsets, spec=_REF_SPEC, name="v")
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(signal,)),)))
    _scoped(dataset, record, TimeInterval(start_us=150_000, end_us=350_000))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    [kept] = masked.records[0].signals
    # The first and the last sample stay as missing values, so the Signal keeps its window.
    assert kept.time_offsets_us().tolist() == [0, 200_000, 300_000, 500_000]
    assert kept.to_arrow().to_pylist() == [None, 2, 3, None]
    assert kept.span_us == signal.span_us


def test_signals_on_one_irregular_axis_keep_the_same_time_offsets(tmp_path):
    dataset = _noted()
    offsets = [i * 100_000 for i in range(10)]
    axis = IrregularAxis.spanning(offsets)
    a, b = (
        Signal.from_loader(
            name=name,
            spec=_REF_SPEC,
            time_axis=axis,
            loader=lambda factor=factor: pa.array(np.arange(10, dtype=np.float32) * factor),
            n_values=10,
            time_offsets_loader=lambda: pa.array(offsets, type=pa.int64()),
        )
        for name, factor in (("a", 1), ("b", 10))
    )
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(a, b)),)))
    _scoped(dataset, record, TimeInterval(start_us=150_000, end_us=350_000, time_series=(a,)))
    _scoped(dataset, record, TimeInterval(start_us=650_000, end_us=850_000, time_series=(b,)))

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    kept_a, kept_b = masked.records[0].signals
    # Each keeps the samples that either keeps, and the first and the last, but only its own values.
    assert kept_a.time_offsets_us().tolist() == [0, 200_000, 300_000, 700_000, 800_000, 900_000]
    assert kept_b.time_offsets_us().tolist() == kept_a.time_offsets_us().tolist()
    assert _present_values(kept_a) == [2, 3]
    assert _present_values(kept_b) == [70, 80]
    with TimeFWriter(tmp_path, masked) as writer:
        writer.write()


def _rendered_parts(task):
    """Return each rendered part of a task: its text, or its Signal's name and values."""
    parts = render(task, VerbosePromptRenderer())
    return [
        part.text if isinstance(part, TextPart) else (part.signal.name, part.signal.to_arrow().to_pylist())
        for part in (*parts.input, *parts.target)
        if isinstance(part, TextPart | SignalPart)
    ]


def test_each_task_renders_the_same_values_after_the_mask():
    dataset = _noted()
    irregular = Signal.from_irregular(
        np.arange(10, dtype=np.float32), time_offsets_us=[i * 100_000 for i in range(10)], spec=_REF_SPEC, name="irr"
    )
    record = dataset.add_record(record=Record(sources=(Source(name="m", signals=(_signal("reg", 0), irregular)),)))
    _scoped(dataset, record, TimeInterval.seconds(0.25, 0.5), TimeInterval.seconds(0.7, 0.9))
    before = [_rendered_parts(task) for task in dataset.tasks]

    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)

    assert [_rendered_parts(task) for task in masked.tasks] == before
    assert all(signal.to_arrow().null_count for signal in masked.records[0].signals)


def test_mask_writes_a_release_read_from_disk(tmp_path):
    # A Signal that a task covers whole keeps its values, but gets the reason in its spec, as the other one does.
    dataset = _noted("a", "b")
    a, b = dataset.records
    _scoped(dataset, a, None)
    _scoped(dataset, b, TimeInterval.seconds(0, 0.25))
    base = _base(tmp_path, dataset)
    with TimeFReader(open_local_version(base)) as reader:
        masked = mask_outside_task_scopes(reader.read(), missing=_REMOVED)
        masked._metadata = masked.metadata.model_copy(update={"dataset_version": Version(1, 0, 1)})
        with TimeFWriter(tmp_path / "base", masked) as writer:
            writer.write()

    with TimeFReader(open_local_version(base.parent / "1.0.1")) as reader:
        restored = reader.read()
    assert [len(_present_values(record.signals[0])) for record in restored.records] == [16, 4]


def test_mask_round_trips_with_the_missing_values(tmp_path):
    dataset = _noted("a")
    [record] = dataset.records
    _scoped(dataset, record, TimeInterval.seconds(0.25, 0.5))
    masked = mask_outside_task_scopes(dataset, missing=_REMOVED)
    with TimeFWriter(tmp_path, masked) as writer:
        writer.write()

    with TimeFReader(open_local_version(tmp_path / "test/pair/1.0.0")) as reader:
        [signal] = reader.read().records[0].signals
        assert _present_values(signal) == [4, 5, 6, 7]
        assert signal.spec.missing == _REMOVED


def test_edit_version_removes_the_signals_first_and_forwards_cascade(tmp_path):
    dataset = _noted("a", "b")
    a, b = dataset.records
    sig_a, sig_b = a.signals[0].id, b.signals[0].id
    dataset.add_tasks(
        tasks=[
            TSEditingTask(inputs=(b,), targets=(a.signals[0], "denoised")),
            TSEditingTask(inputs=(a,), targets=(b,)),
        ]
    )
    base = _base(tmp_path, dataset)
    version = Version(1, 0, 1)
    # The Signals go first; sig-b, a Signal of the removed b, is left to b's removal.
    with pytest.raises(TimeFEditError, match=re.escape(f"removing signals [{sig_a}] would dangle tasks")):
        edit_version(base, dataset_version=version, remove_record_ids=[b.id], remove_signal_ids=[sig_a, sig_b])
    with pytest.raises(TimeFEditError, match="takes a collection of IDs, not the string"):
        edit_version(base, dataset_version=version, remove_record_ids="1")  # ty: ignore[invalid-argument-type]
    with pytest.raises(TimeFEditError, match="takes a collection of IDs, not the string"):
        edit_version(base, dataset_version=version, remove_signal_ids="1")  # ty: ignore[invalid-argument-type]
    # A Signal of a removed record is left to that removal, so it names no unknown Signal.
    out = edit_version(
        base, dataset_version=version, remove_record_ids=[b.id], remove_signal_ids=[sig_a, sig_b], cascade=True
    )
    with TimeFReader(open_local_version(out)) as reader:
        edited = reader.read()
    assert ([record.id for record in edited.records], edited.tasks, edited.records[0].signals) == ([a.id], (), ())
