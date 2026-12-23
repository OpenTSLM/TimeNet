# Connector anatomy

Deep reference for the `add-dataset-connector` skill. Everything here is verified against the code on
this branch. Anchor files:

- Contract: `packages/timenet/src/timenet/connectors/base.py`
- Bases: `packages/timenet-connectors/src/timenet_connectors/bases/{huggingface,physionet}.py`
- Discovery: `packages/timenet-connectors/src/timenet_connectors/discovery.py`
- Build CLI: `packages/timenet-connectors/src/timenet_connectors/builder/cli.py`
- Worked examples: the `chengsenwang/tsqa`, `physionet/ecg_qa_cot`, and `timenet/hello_world` connectors

## The `BaseConnector` contract

`BaseConnector(ABC, Generic[TRaw])` in `timenet.connectors`. `TRaw` is the whole value that `download` hands to
`convert`: one handle dataclass, a list of file refs, a part-to-path mapping (Hub connectors), or `None`.

- `download(self, cache_dir: Path) -> TRaw` (abstract): fetch/discover raw source files, return
  a lightweight handle. I/O only, no parsing, idempotent for a given `cache_dir`.
- `convert(self, raw: TRaw, /) -> TimeFDataset` (abstract): parse the download result into a
  `TimeFDataset`. CPU only, no network. The parameter is positional-only, so name it as you like
  (`source`, `recordings`).
- `metadata(self) -> DatasetMetadata` (**concrete**, do not override): loads and validates the card via
  `DatasetMetadata.from_yaml`. By convention the card is `dataset.yaml` beside the connector module;
  set the `CARD` class var to point elsewhere. (Some docs call `metadata` abstract; it isn't.)
- The connector has no write method. The engine function `timenet.engine.store_dataset()` derives the
  schema if missing and streams the dataset through `TimeFWriter`.

Connectors take **no constructor arguments** (configuration comes from the environment). End with a
module-level `CONNECTOR = <YourClass>`.

## Discovery and the folder layout

A connector is a package folder, not a flat file:

```
packages/timenet-connectors/src/timenet_connectors/datasets/<org>/<name>/
  __init__.py      # re-exports CONNECTOR (and the class) from connector.py
  connector.py     # the BaseConnector subclass; ends with CONNECTOR = <YourClass>
  dataset.yaml     # the dataset card, read by metadata()
  README.md        # notes for users; lists every data fix (required with the
                   # `has-data-fixes` tag, otherwise optional)
  requirements.txt # the libraries this connector needs, installed into the
                   # environment its build runs in (optional)
```

`discovery.resolve(dataset_id)` imports only the one module and reads its `CONNECTOR`.
`discovery._module_name` maps the id to the module path: org lowercased, leaf hyphens to underscores, so
`chengsenwang/tsqa -> ...datasets.chengsenwang.tsqa` and `physionet/ecg-qa-cot -> ...datasets.physionet.ecg_qa_cot`.
The org folder needs its own `__init__.py` (a namespace package that exposes no `CONNECTOR`).

## The dataset card (`dataset.yaml`)

```yaml
# yaml-language-server: $schema=https://docs.timenet.ai/schemas/dataset-card-v1.schema.json
yaml_schema_version: 1
dataset_id: chengsenwang/tsqa
dataset_version: 1.0.0
name: TSQA
description: "Time-series question answering: a series plus a question/answer per record."
license: Apache-2.0
domains:
  - general
tags:
  - qa
  - time-series
  - huggingface
```

`dataset_id` must equal the id the connector is built under. `license` must be a valid `License`;
`domains` valid `Domain` values. The card is validated on load (needs the `build` extra, which
`timenet[build]` pulls in); errors raise `TimeNetInvalidCardError`.

## Base connectors to reuse

### `BaseHuggingFaceConnector` (`bases/huggingface.py`)
`BaseHuggingFaceConnector(BaseConnector[Mapping[str, Path]])` downloads files from a Hub dataset at a pinned
commit. Pass these class keywords:

- `hf_repo`: the Hub repo id.
- `source_revision`: a 40-character commit, not a branch, so every rebuild reads the same files.
- `source_files`: part name -> file path in the repo.

The base stores them as `HF_REPO`, `SOURCE_REVISION`, and `SOURCE_FILES`. A missing keyword or a
bad revision fails when Python defines the class.

The base fills `source_url` and `source_revision` in the dataset metadata from `HF_REPO` and
`SOURCE_REVISION`. The card can omit both fields. Keep `source_url` in the card. The docs catalog,
and `get_card()` for a release that is not built, read the card file without the connector. If the
card sets one of the fields to a different value, the build fails. Do not copy `HF_REPO` or
`SOURCE_REVISION` into dataset annotations.

`download` is inherited. It returns the local path of each part, in `SOURCE_FILES` order. Declare
`huggingface_hub>=1.1` in the connector's `requirements.txt`, and set `HF_TOKEN` for gated or
private datasets. Implement `convert(self, files: Mapping[str, Path])` and read a file as
`files["train"]`.

To read the Hub's parquet conversion instead of the original files, pin the commit that
`refs/convert/parquet` points to and read the files with `ParquetDataReader` and a connector-owned
`DataRow` schema.

### `BasePhysioNetConnector` (`bases/physionet.py`)
`BasePhysioNetConnector(BaseConnector[TRaw])`. Implement `download` and `convert`. Its two helpers read
records through `wfdb`, which the base imports lazily so that `--no-isolation` stays usable while you
write the connector:
- `_read_header(record_base)`: WFDB header (`fs`, `sig_len`, `sig_name`), no signal decode.
- `_lead_loader(record_base, lead_idx) -> Callable[[], pa.Array]`: lazy float32 loader for one lead's
  physical signal.

The base does not fetch the archive. Call `ensure_archive` / `download_files` from
`timenet_connectors.download`. The connector's `requirements.txt` then declares `wfdb` plus whatever
its download path needs. `physionet/ecg_qa_cot` pulls PTB-XL from `s3://physionet-open/`, which goes
through boto3, so it names `boto3` too.

## Building the dataset in `convert`

Populate a `TimeFDataset` (`from timenet.dataset import Record, Signal, Source, TimeFDataset`):

- `Signal.from_values(values, *, spec, name, time_axis)`
  is the shortcut when you already hold the values in memory. It checks them against the spec,
  keeps them in memory, and takes `n_values` from the array length. If the source has one
  arbitrary time offset per point, use
  `Signal.from_irregular(values, *, time_offsets_us, spec, name)` instead. It derives the axis
  from the stream. Use `Signal.from_loader(..., loader=<Callable[[], pa.Array]>, n_values=...)`
  only for lazy sources (files, remote shards).
- `spec` is a `TimeSeriesSpec(spec_type=..., name=..., unit_value=ureg.<unit>, data_source=...)`.
  Units come from the shared pint registry `ureg` (`from timenet.types import ureg`). Optional
  `data_source=DataSource(data_source_type=..., name=..., provider=...)`.
- A spec allows no missing timestep by default, so a `None` value fails the build. If the source
  has gaps, say why on the spec: `missing=MissingValues(reason=MissingReason.SENSOR_GAP)`. The
  writer records how many timesteps each signal misses, as `Signal.null_count`. Keep a null a
  null: never fill a gap.
- Group signals under a `Source("name", signals=[...])`. Then
  `dataset.add_record(Record(sources=[source]))` registers the record and returns it. A collection
  field such as `sources`, `signals`, or `inputs` takes any iterable and stores a tuple. A
  windowed record says so through its axis: `RegularAxis.at_index(...)` moves the origin into the
  recording.
- Attach annotations when you build the owner. `TimeFDataset`, `Record`, `Source`, `Signal`, and
  every task take `annotations=[...]`, a list of `Annotation` objects:
  `Record(sources=[source], annotations=[Annotation("key", value=value)])`. `Annotation` takes
  only `key` by position. For an annotation that is not always present, build the list first and
  append to it.
- Use `owner.annotate(annotation)` only in these cases. The owner exists already, for example a
  Record that you import from a parent. A task refers to the annotation in `input_annotations` or
  `target_annotations`, so you need the occurrence that the call returns.
  `record.add_annotations([...])` does the same for a batch and returns a tuple. A constructor
  attaches a new occurrence of each annotation, so one `Annotation` object can go to several
  owners. A task can also refer to an occurrence that it takes from the owner, for example
  `record.annotations[0]`.
- There is one annotation class, and its `span` gives its shape. No span means the whole record.
  `span=TimePoint.seconds(...)` means a time offset. `span=TimeInterval.seconds(...)` means a region.
- For text that the connector reads from a source file, use `LazyText(function)` as the
  annotation value. Import it from `timenet.types`. The function returns the string. If you know
  its number of characters, pass it as `length=n` and every read checks the result against it.
  The writer stores this text in a separate payload file so readers can load it on request. For a
  list of strings, use `LazyTextList`, with the number of strings as `length` if you know it.
- `dataset.add_task(<Task>(inputs=[record], ...))` registers one task and returns it. Pass one
  target as a bare value: `targets="walking"`.
  `dataset.add_tasks([...])` takes an iterable and registers the batch all-or-nothing. The task
  names its input records itself. Set `scope` and `from_tasks` on the task too. A batch can derive
  from its own members in any order.
- You cannot pass ids. The dataset gives every record, signal, and task a read-only int `id` when
  you add it. Sources, axes, and annotations have no id. Put upstream identifiers (a recording
  name, an `ecg_id`) in `Record.metadata` or in an annotation, for example
  `metadata={"ecg_id": 17}`. A span takes Signal objects in `time_series`, not ids.
- Keep a Python reference to any annotation or task you reference later and pass that object. When
  you look objects up by an upstream key, keep a local dict keyed by that key, not by a derived id
  string.

## Task types (`timenet.types.tasks`)

The task **class** is the type tag (used by `search(task=...)`); the instance carries the payload.

Every task shares one set of fields on the `Task` base: `inputs`, `prompt`, `scope` (a `Span` that
narrows the input), `input_annotations`, `targets` / `target_annotations`, `rationale`, `from_tasks`.
So the type only says what *kind* of answer it is.

| Task | Answer | Extra payload |
| --- | --- | --- |
| `ClassificationTask` | `target: str` (a label) | Required `label_set`: a `LabelSet` that defines the allowed labels, their descriptions, and how many labels a target can contain. |
| `AnswerTask` | `targets: tuple[str, ...]` (free text, which is a caption when there is no `prompt`) | — |
| `ScalarPredictionTask` | `target: float` | optional `unit`, `target_name` |
| `TemporalLocalizationTask` | `target: tuple[Span, ...]` | `mode` (`SPARSE` / `EXHAUSTIVE`) |
| `ForecastingTask` | the produced series | `context_record_ids`, `target_record_id` |
| `TSEditingTask` | the produced series | `source_record_id`, `target_record_id` |
| `TSGenerationTask` | the produced series | `target_record_id` |
| `TSCorrespondenceTask` | `targets: tuple[Record, ...]` | `candidate_records` |

The three series-output tasks set `answer_is_record` and locate their answer by record id instead of
filling `target`. Every other task needs exactly one of `target` or `target_annotation_ids` (the latter
points at stored annotations instead of copying them into the task row); `add_task` enforces that, plus
the bounds of every `Span` the task carries.

## Worked example: `chengsenwang/tsqa` (HuggingFace, QA)

`connector.py`:

```python
import json
from collections.abc import Mapping
from pathlib import Path

from pydantic import ConfigDict, Field
from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.types import Annotation, AnswerTask, TimeSeriesSpec, ureg
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, ParquetDataReader


_SPEC = TimeSeriesSpec(
    spec_type="tsqa_series",
    name="TSQA Series",
    unit_value=ureg.dimensionless,
)


class TSQARow(DataRow):
    model_config = ConfigDict(extra="ignore")
    series: str = Field(alias="Series")
    task: str = Field(alias="Task")
    label: str | None = Field(default=None, alias="Label")
    question: str = Field(alias="Question")
    answer: str = Field(alias="Answer")


class TSQAConnector(
    BaseHuggingFaceConnector,
    hf_repo="ChengsenWang/TSQA",  # the external Hub repo id (keeps its own casing)
    # The commit refs/convert/parquet pointed to: the Hub's parquet conversion of the CSV.
    source_revision="22518209e3ee6302be4b4957f2692b3e8de849c3",
    source_files={"train": "default/train/0000.parquet"},
):
    """Connector for the TSQA time-series QA dataset (Hub repo ``ChengsenWang/TSQA``)."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one record per row: the parsed series plus its question-and-answer task.

        Args:
            files: The parquet file of each part.

        Returns:
            The populated :class:`~timenet.dataset.TimeFDataset`.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for path in files.values():
            for row in ParquetDataReader(path, TSQARow).iter_rows():
                series = json.loads(row.series)
                signals = series if series and isinstance(series[0], list) else [series]
                time_series = [
                    Signal.from_values(
                        values,
                        spec=_SPEC,
                        name=f"c{signal}",
                        time_axis=OrdinalAxis(),
                    )
                    for signal, values in enumerate(signals)
                ]
                annotations = [Annotation("task", value=row.task)]
                if row.label:
                    annotations.append(Annotation("label", value=row.label))
                record = Record(sources=[Source("TSQA series", signals=time_series)], annotations=annotations)
                dataset.add_record(record)
                dataset.add_task(AnswerTask(inputs=[record], prompt=row.question, targets=row.answer))
        return dataset


CONNECTOR = TSQAConnector
```

`__init__.py`:

```python
from timenet_connectors.datasets.chengsenwang.tsqa.connector import (
    CONNECTOR as CONNECTOR,
    TSQAConnector as TSQAConnector,
)
```

## PhysioNet notes: `physionet/ecg_qa_cot`

Subclasses `BasePhysioNetConnector[EcgQaCotSource]` where `EcgQaCotSource` is a frozen dataclass
that holds the paths of the fetched files. `download_async` calls `ensure_archive` / `download_files`
and returns one `EcgQaCotSource`. `convert` builds one record per recording and keeps the records in
a local dict keyed by the PTB-XL `ecg_id`. It stores the `ecg_id` and the PTB-XL `patient_id` in
`Record.metadata`, and attaches whole-record `split`, `sex`, and `age` annotations. The sex and age
come from `ptbxl_database.csv`. Per-question metadata (question_type, template_id, answer_options,
clinical_context) are value-deduped dataset annotations that the tasks reference. The connector
builds the clinical context from `ptbxl_database.csv`. It streams one
`AnswerTask(inputs=[record], prompt=..., rationale=<CoT>, targets=<label>)` per question.
`_leads_for` reads the WFDB header for `fs`/`sig_len`/`sig_name` and builds one lazy `Signal` per
lead. All tasks for a recording point at its one record. Records do not share a series. See its
`connector.py` for the full pattern.

## Fixture-based test pattern

Tests live beside their connector, in `<org>/<name>/tests/`. Mirror the `chengsenwang/tsqa` one at
`packages/timenet-connectors/src/timenet_connectors/datasets/chengsenwang/tsqa/tests/test_connector.py`:
check a tiny raw sample into `tests/fixtures/`, then call `convert()` on it directly and assert on
records, tasks, annotations, and parsed values. No network, no env-var toggles.
