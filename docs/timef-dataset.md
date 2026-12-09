---
icon: lucide/table-2
description: "The in-memory TimeFDataset hierarchy: Tasks, Records, Sources, and Signals."
tags:
  - reference
  - dataset
---

# TimeFDataset

`TimeFDataset` is the in-memory TimeF model. A connector builds ordinary Python objects, registers
them with the dataset, and writes one immutable version. The hierarchy is:

```
Task ──N:M── Record ──1:N── Source ──1:N── Signal
                         └──1:N── Source
Signal ──N:1── TimeAxis
```

`Source` is recursive. `Signal` is the leaf that owns the values, a `TimeAxis`, and a
`TimeSeriesSpec`. Several Signals can reference the same immutable axis or specification object.

Records, Signals, and Tasks have a read-only, positive int64 `id`. The dataset sets it when you add
the object. Sources, axes, and annotations have no ID. The dataset ID is the exception: it stays the
`org/name` string.

IDs carry no meaning. Keep upstream identifiers, such as a patient or ECG number, in `metadata` or
in an annotation. To refer to another object, use the object itself. See [IDs](types.md#ids) for
the rules.

## Signal

A `Signal` is one named stream. Pass `data` to the constructor for eager values. Use
`Signal.from_loader()` with `loader` and `n_values` for lazy values.

```python
from timenet.dataset import RegularAxis, Signal

axis = RegularAxis.from_rate_hz(500)

lead_i = Signal(
    name="I",
    data=lead_i_values,
    time_axis=axis,
    spec=ecg_spec,
)
```

| Field | Type | Description |
| --- | --- | --- |
| `id` | `int` | Read-only identity. Set when the Record joins a dataset. |
| `name` | `str` | Human-readable name within the Source. |
| `spec` | `TimeSeriesSpec` | Unit, dtype, shape, and modality contract. |
| `time_axis` | `TimeAxis` | Regular, irregular, or ordinal placement of values. |
| `data` | array-like | Eager values. Mutually exclusive with `loader`. |
| `loader` | `ArrayHandle` or callable | Lazy values, passed to `Signal.from_loader()`. |
| `n_values` | `int` | Required for a lazy Signal and inferred from eager data. |
| `annotations` | `tuple[Annotation, ...]` | Annotation occurrences attached to this Signal. The constructors accept any iterable. |
| `metadata` | `JsonMapping` | Optional JSON-compatible metadata. |

Read values through `to_arrow()`, `to_numpy()`, and `read_steps()`. These accessors apply the
spec: `to_numpy()` rejects nulls, and tensor values keep their trailing shape.

A Signal keeps its values behind an internal `ArrayHandle` from `timenet.types`, which library code
such as the writer reads directly. The constructor holds eager data in memory. Numeric and boolean
NumPy values stay NumPy, so `to_numpy()` builds no Arrow, and the first Arrow read converts them.
Other values become an Arrow array. `from_loader()` keeps a handle as it is and calls a plain
callable on every read. A loader that reads a step range on its own subclasses `ArrayHandle` and
overrides `read_steps()`; `from_loader()` rejects a plain callable that has its own `read_steps()`.
Two handles over the same function object are equal, so the writer reads time offsets shared
through one function once. The TimeF reader supplies a stored handle, so reading the hierarchy
does not load the arrays.

An irregular Signal also needs its time offsets. Pass `time_offsets_us` to
`Signal.from_irregular()` or `time_offsets_loader` to `Signal.from_loader()`, and read them with
`time_offsets_us()`. Regular axes calculate their offsets from their cadence, and ordinal axes
describe order without a clock.

Pass `annotations=[...]` to the constructor to attach annotations when you build the Signal. Call
`signal.annotate(annotation)` to attach an occurrence to a Signal that exists.

## Source

A `Source` represents a device, sensor, or subsystem. It can contain both direct Signals and child
Sources. [Sources](data-model/sources.md) describes the concept in full.

```python
from timenet.dataset import Source

accelerometer = Source(
    "Accelerometer",
    signals=(acceleration_x, acceleration_y, acceleration_z),
)

imu = Source(
    "IMU",
    sources=(accelerometer, gyroscope, magnetometer),
)
```

| Field | Type | Description |
| --- | --- | --- |
| `name` | `str` | Human-readable Source name. |
| `sources` | `Iterable[Source]`, stored as a tuple | Direct child Sources. |
| `signals` | `Iterable[Signal]`, stored as a tuple | Signals produced directly by this Source. |
| `annotations` | `Iterable[Annotation]`, stored as a tuple | Annotation occurrences attached to this Source. |
| `metadata` | `JsonMapping` | Optional device, sensor, or subsystem metadata. |

`walk_sources()` and `walk_signals()` traverse a complete subtree. TimeNet rejects cycles, a Source
with two parents, and a Signal with two owners.

Sources group Signals. All timed Signals in a Record use its common relative origin.

Pass `annotations=[...]` to the constructor to attach annotations when you build the Source. Call
`source.annotate(annotation)` to attach an occurrence to a Source that exists. A selection attaches
annotation content to several Signals in one operation:

```python
source.select(signals=(lead_i, lead_ii)).annotate(annotation)
source.select(signal_names=("I", "II")).annotate(annotation)
```

Object selection is the safer form. Name selection is useful when only names are available and
fails if a name is absent or ambiguous.

## Record

A `Record` is one recording session. It owns one or more root Sources and can carry session-level
annotations and metadata:

```python
from timenet.dataset import Record
from timenet.types import Annotation

record = Record(
    sources=(imu,),
    annotations=[Annotation("condition", value="healthy")],
    metadata={"site": "lab-a", "session": "record-123"},
)
```

| Field | Type | Description |
| --- | --- | --- |
| `id` | `int` | Read-only identity. Set when the Record joins a dataset. |
| `sources` | `Iterable[Source]`, stored as a tuple | Root Sources in the recording hierarchy. |
| `annotations` | `Iterable[Annotation]`, stored as a tuple | Annotation occurrences attached to this Record. |
| `metadata` | `JsonMapping` | Optional session metadata. |
| `start_time` | `TimeOrigin` | Common relative zero with an optional absolute timestamp. |
| `time_span` | `TimeInterval \| None` | Optional overall session interval. |

`record.signals` flattens every Signal in the hierarchy. `walk_sources()` and `walk_signals()` expose
the same deterministic traversal used by the writer.

Pass `annotations=[...]` to the constructor to attach annotations when you build the Record. Call
`record.annotate(annotation)` to attach an occurrence to a Record that exists. `time_point()` and `time_interval()`
convert wall-clock values against the Record origin. They require a known absolute timestamp.

Store subject identifiers as a list-valued record annotation. Omit it for a record with no subjects:

```python
from timenet.dataset import Record
from timenet.types import Annotation

record = Record(
    sources=(imu,),
    annotations=[Annotation("subject_ids", value=["patient-1", "patient-2"])],
)
```

## Task

`Task` is the base class of the concrete tasks and cannot be built itself: each concrete class
sets its `task_type`. A concrete task such as `AnswerTask` or `ClassificationTask` refers directly
to one or more input Records:

```python
from timenet.types import AnswerTask

task = AnswerTask(
    inputs=(record,),
    prompt="Diagnose this patient.",
    targets="The recording shows no cardiac activity.",
)
```

The Task-to-Record relationship is many-to-many. One Task can compare several Records, and one
Record can appear in many Tasks. The ordered `targets` tuple accepts text, numbers, booleans,
Records, Signals, and spans. `targets=None` means that `target_annotations` supplies the answer. An
empty tuple is an explicit empty answer.

Tasks can also hold input or target Annotation references, references to parent Tasks, task-level
annotations, and optional metadata. The DuckDB storage layer turns these object references into
normalized ID relationships and restores the objects when it reads the dataset.

A Task may name its `split`: `train`, `validation`, or `test`. `get_train()`, `get_validation()`,
and `get_test()` return the Tasks of one split. `get_splits(Split.TRAIN, Split.VALIDATION)` selects
their union in dataset order without changing assignments. `get_all()` returns every Task;
`iter_tasks(split=...)` filters a stream by one split or an iterable of splits.
See [Tasks](data-model/tasks.md#splits).

## Building a dataset

Register complete Records independently of Tasks. This supports datasets with or without labels:

```python
from timenet.dataset import TimeFDataset
from timenet.types import Annotation

dataset = TimeFDataset(
    metadata=metadata,
    annotations=[Annotation("source_revision", value="4f2a9c1")],
)
dataset.add_record(record)
dataset.add_task(task)
```

`annotations` is optional. It takes an iterable of `Annotation` objects and attaches each one to the
dataset in order, as `dataset.annotate()` does. A dataset annotation cannot have a `span`.

`add_record()` validates hierarchy ownership. It rejects a Record that is already in a dataset,
and a Source or Signal that another Record owns. It then gives the Record and its Signals their IDs.
`add_task()` validates referenced objects, the answer representation, and temporal scopes. A
validation error leaves the dataset unchanged.

For a large corpus, `set_task_stream()` accepts a re-iterable task source. The writer validates and
inserts that stream once without retaining every Task in memory.

## Annotations

The same `Annotation` type can annotate a Dataset, Task, Record, Source, Signal, or label set. Each of
them takes `annotations=[...]` at construction. This is the usual way to attach annotations. Use
`annotate()` when the owner exists already, or when a Task refers to the occurrence that the call
returns.

Annotation content is immutable and reusable. Every call to `annotate()` and every constructor creates
a separate occurrence, so a long payload can be stored once while its occurrences carry independent
placement, confidence, and provenance. `Annotation` is final: reuse content through a constant, or a
builder function for content that varies, as [Annotations](data-model/annotations.md#reuse-content)
shows.

```python
from timenet.dataset import Record
from timenet.types import Annotation, TimePoint

male = Annotation("patient_sex", value="male")
record = Record(sources=(imu,), annotations=[male])

lead_i.annotate(
    Annotation(
        key="lead_status",
        value="Lead fell off",
        span=TimePoint.seconds(6),
    )
)
```

## Schema and persistence

`derive_schema()` collects the time-series specifications, annotation descriptors, and concrete Task
types found in the dataset. Annotation descriptors come from every owner: the Dataset, Records,
Sources, Signals, Tasks, and label sets. The Tasks of a task stream are not read here. The writer
adds their keys to the schema while it writes them. It does not load Signal values.

Write a version with the declarative helper:

```python
from timenet.values_backends import ValuesBackend

version_path = dataset.write(
    path="./registry",
    values_backend=ValuesBackend.PARQUET,
)
```

Open a local version with [`TimeFReader.open()`](timef-reader.md). The reader's `read()` returns
the dataset with lazy Signal values:

```python
from timenet.reader import TimeFReader

with TimeFReader.open(version_path) as reader:
    dataset = reader.read()
```

The stored version contains `manifest.json`, an immutable `control.duckdb`, and a Parquet or Zarr
values plane. See [TimeF format](timef-format.md) and [TimeFWriter](timef-writer.md) for the physical
layout.

See the [API reference for `timenet.dataset`](api/timenet.dataset.md) for the full symbol listing.

## Importing from a parent

A child dataset copies objects from a parent release with `import_from()`. A parent release is one
version of another dataset. The child must declare the parent in `metadata.parents`, under a parent
alias. A parent alias is the name that the child gives the parent.

```python
from timenet.reader import TimeFReader

with TimeFReader.open(parent_path) as parent:
    imported = child.import_from(parent, records=[12, 13])
copy = imported.records[12]
```

The unit of import is an object with an ID. Records, Signals, and tasks have IDs. An import makes
sure that each selected object, and each object that it needs, is in the child. If the child holds a
copy of the object, the import uses that copy as it is, with the edits of the child. Otherwise, the
import copies the object under a new ID. This includes an object that the child removed.

Sources and annotations have no IDs. They come only with the Records and Signals that they belong
to. An import can also add them to a copy that the child holds, as [Later imports](#later-imports)
describes.

### The parent

Pass a reader of the parent release. The child must declare that exact release. A card declares each
release under one alias only, and the import uses that alias. An alias imports one release only.

Each import records the parent in the child. `parent_cards` holds a copy of the card of each
parent, by parent alias. `lineage` holds the card of each ancestor release. An ancestor release is a
parent, a parent of a parent, and so on.

An import does not change the card of the child. Each card keeps the `access` level and the
`access_url` that its author declared. A parent can be credentialed, and the card of its child can
still say `open`. The effective access level of a dataset is the strictest level of its own card and
of the cards in its `lineage`. A user must have this level of access to use the data of the dataset.

`timenet info` shows the effective access level and the page of each card that requires access.
Before a build, a release has no lineage yet. So for a release that only a connector provides,
`timenet info` shows the level of its own card. If the card declares parents, the access row says
so, for example `open (this card only: the access of its 2 parents is known after a build)`.
`effective_access()` and `access_requirements()` in `timenet.types.access` return the same
information.

### Records

`records=` copies each Record whole: its Sources, its Signals, and the annotations on each of them.
Each copy is a Record of the child. The copy and its Signals get new IDs in the child. The copy has
its own metadata and its own annotations, so an edit of the copy does not change the parent.

The annotations of the parent dataset itself come only with a task that references them. If the
child holds a copy of a selected Record, the import uses that copy. It adds only what the copy lacks,
as [Later imports](#later-imports) describes.

Copies keep the time axes of the parent. If Records share a time origin in the parent, their copies
share one time origin in the child. This is also true when separate imports copy them.

A copy does not duplicate the stored values of the parent. It reads them from the parent release,
unless the import loaded them, and a written child stores none of them. So a written child needs the
parent release.

Each call reads the selected Records, and the Records that hold the selected Signals, from the
parent in one batch, without their stored values. Select many objects in one call, not one object
per call.

By default, the import loads no stored values. To load them during the import, pass `load=`, as for
`TimeFReader.get_many()`. The import then loads these values on the copies of the selected Records
and Signals, also on a copy that the child holds already. It does not load the other Signals of a
partial copy. A value that a copy holds already does not load again. With `load=LoadPlan.ALL_EAGER`,
you can read these copies after the parent reader closes.

If an import fails partway, the Records that it copied stay in the child. Fix the cause and repeat
the call. An import is safe to repeat.

### Signals

`signals=` copies each selected Signal with its annotations. The Signal goes into a copy of its
Record, below copies of the Sources above it. Such a copy holds only the Signals that an import
selected or needed, so it is a partial copy.

A partial copy keeps the annotations of the Signals that it holds. The window of a Signal is the time
range that its values cover. The copy keeps an annotation of a Record or Source in these cases:

- The copy holds every Signal below that Record or Source.
- The annotation has no span.
- The span of the annotation lies inside the windows of the Signals that the copy holds below that
  Record or Source.

If a Record has a `time_span`, that session span takes the place of the windows. So a partial copy
of such a Record keeps every Record annotation inside the session.

### Tasks

`tasks=` copies each selected task with the objects that it references:

- Its input Records, its candidate Records, and its Record targets come whole, as `records=` copies
  them.
- Each Signal target comes in a partial copy of its Record, as `signals=` copies it. If that
  Record holds an annotation that the task references, the Record comes whole.
- The tasks that it derives from through `from_tasks` come too, with the objects that they
  reference. So do the tasks that those tasks derive from, and so on.

Each task copy references the copies in the child, not the objects of the parent. It holds copies of
the annotations of the task itself. It gets the next task ID of the child. You can find it by its
parent ID, as [Find a copy by its parent ID](#find-a-copy-by-its-parent-id) describes.
`imported.tasks` holds the copy of each selected task, by its parent ID.

If the child holds a copy of a task, the import uses that copy as it is, with the edits of the
child. It does not read that task from the parent again. If an edit removed some references of the
copy, they stay removed. A new task copy that derives from a task copy in the child references that
copy.

The import refuses a `TSCorrespondenceTask` without `candidate_records`, because the candidates of
such a task are all Records of the parent. For a child that streams its tasks, the import rejects
`tasks=`.

Each call reads the selected tasks, the tasks that they derive from, and the Records that they
reference in one batch, before the other Records. This read loads no stored values either. `load=`
loads them on the task copies, and on the copies of the Records and Signals that the tasks need. The
task copies register after every Record, all together or not at all. If they fail, the Records that
the call copied stay. The child then holds no task copy of the call, and no annotation that the call
attached for the task copies.

#### Annotation references

A task can reference annotations in `input_annotations` and `target_annotations`. Each of these
annotations lies on the parent dataset itself or on a Record that the task references, as
[Annotations](data-model/annotations.md#use-annotations-in-tasks) describes. So the import copies
the Record of each referenced annotation. The Records that the task names come whole. A Record of a
Signal target that holds a referenced annotation comes whole too.

Annotations have no IDs, so the import cannot find their copies by a parent ID. Instead, the import
resolves each reference to the matching occurrence on the copy of its owner. The owner is the
Record, Source, or Signal that holds the annotation. A match is equal to the annotation of the
parent in every field, for example the key, the value, and the span.

If the child previously changed or removed that occurrence on its copy, the import attaches a copy
of the annotation of the parent next to it. The task copy then references the attached copy. The
occurrence that the child changed stays as it is.

An annotation on the parent dataset itself comes to the child dataset with the first task that
references it. The other annotations of the parent dataset do not come. If the tasks of one call
reference identical occurrences, each occurrence gets its own copy. References in separate calls can
share one copy.

### Later imports

A later import reuses the copies that the child holds, and adds to them in place. If the call selects
or needs a Signal that a copy lacks, the import adds the Signal to the copy. It also adds the
Sources above the Signal that the copy lacks. Then it attaches the annotations that the copy keeps
now, by the rules in [Signals](#signals), and did not keep before. Other annotations and the edits of
the child stay as they are. So an import of a whole Record completes a partial copy.

The import checks a copy that it adds to, as for a new Record. For example, a new Signal must lie
inside the `time_span` of the copy. If a check fails, the import fails and restores the copy as it
was.

A Signal that an import adds goes below the copy of its Source. The import finds that copy through
the Signals that it imported below the Source before, or else by the name of the Source. Sibling
Sources have distinct names. If the child moved or renamed Sources of the copy, the import can find
another Source, or it fails.

Do not assign `Source.signals` or `Source.sources` on a copy. A later import can then attach an
annotation that the copy already holds a second time. To remove a Signal from a copy, use
`remove_signals()`.

`remove_signals()` is in `timenet.dataset.edit`. It also drops each annotation that the copy keeps
only because it holds that Signal, by the rules in [Signals](#signals). A later import that copies
the Signal back then attaches these annotations once.

### Find a copy by its parent ID

A copy gets its own ID in the child. Nothing derives that ID from the parent ID. To find the copy of
a parent object in a written child, pass the parent ID and the parent alias:

```python
from timenet.types.reference_keys import ParentAlias

with TimeFReader.open(child_path) as reader:
    copy = reader.get(Record, 12, parent=ParentAlias("ptbxl"))
```

In memory, `import_from()` returns the copies by their parent IDs.

A later import reuses the copies that the child holds, also after you write the child and read it
back. If you removed a copy, a later import copies the object again, under a new ID. So remove
imported objects after your last import.

An edit with `remove_records()` or `remove_signals()` keeps the parent cards and the lineage of the
child. A later import into the new dataset reuses each copy that the edit keeps. `edit_version()`
does the same for the version that it derives. A reader of that version finds its copies by their
parent IDs.

## Keep a few tasks

`keep_tasks()` in `timenet.dataset.edit` returns a new dataset with only the given tasks. The tasks
keep their IDs. A Record stays if a kept task references it. Useful to cut a small dataset, such as
a test fixture, out of a large one:

```python
from timenet.dataset.edit import keep_tasks

with TimeFReader.open(path) as reader:
    small = keep_tasks(reader.read(), [12, 40])
```

## Keep only the values that tasks cover

A few tasks can still hold long Records, such as a day of 100 Hz acceleration for a task that
classifies a 10 s window. `mask_outside_task_scopes()` in `timenet.dataset.edit` returns a new
dataset in which every value that no task covers is missing:

- A time scope covers the values of the Signals that it selects inside its window. A step scope
  covers the steps of its Signal.
- A task without a scope, or with a point scope, covers its inputs whole. So does a task for each
  other Record that it references, such as a candidate.
- A value that one task covers stays.

IDs, time axes, scopes, and annotations do not change, so a task sees the same values as before. A
written release stores no missing value, so the release stays small. You give the reason for the
missing values:

```python
from timenet.dataset.edit import mask_outside_task_scopes
from timenet.types import MissingReason, MissingValues

removed = MissingValues(
    reason=MissingReason.REDACTED,
    description="Removed from the test fixture.",
)
small = mask_outside_task_scopes(dataset, missing=removed)
```

Each Signal of a spec type that has a missing value afterwards gets this reason in its spec, so that
the spec type keeps one spec. A spec that already allows missing values keeps its own reason.
