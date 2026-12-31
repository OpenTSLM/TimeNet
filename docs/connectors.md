---
icon: lucide/cable
description: "Write a BaseConnector to turn a raw source into a TimeFDataset."
tags:
  - guide
  - connectors
---

# Connectors

A connector is the unit of dataset integration. Each dataset has one connector class. A connector
fetches raw data and converts it into a [`TimeFDataset`](timef-dataset.md). A connector has no
knowledge of the registry, the engine, or other connectors. A child connector reads its parent
releases only through the readers that the engine passes to it. The consumer SDK never imports
connector code. If the [sources](client.md#choose-the-sources) of a client include
`InstalledConnectors()`, `TimeNet.load` builds a missing dataset through the `timenet.builders`
entry point. To turn this off, leave `InstalledConnectors()` out of the list, or set
`TIMENET_AUTO_BUILD=false` for the default list.

`BaseConnector` is the connector contract in the `timenet` package. Concrete connectors ship in
`timenet-connectors`, beside their [dataset cards](manifest.md).

---

## `BaseConnector`

```python
from pathlib import Path
from timenet.connectors import BaseConnector
from timenet.dataset import TimeFDataset

class MyConnector(BaseConnector[MySource]):
    def download(self, cache_dir: Path) -> MySource: ...
    def convert(self, source: MySource) -> TimeFDataset: ...
```

The two stages stay separate. This lets the engine drive
`download -> convert -> derive_schema -> store_dataset`.

| Method | Nature | Contract |
| --- | --- | --- |
| `download(cache_dir)` | I/O only | Fetch or find raw files and return a lightweight handle to them. The method is idempotent and does not parse data. |
| `convert(raw)` | local work | Parse the download result into a `TimeFDataset`. Do not use the network. |
| `compose(raw, context)` | local work | Build a child dataset from the download result and the opened parent releases. The default calls `convert(raw)`. |

A connector must implement `download` or `download_async`. It must also implement `convert` or
`compose`. If either pair has no implementation, Python raises `TypeError` during connector
creation.

If the card declares parents, you must implement `compose`, as
[Compose a child dataset](#compose-a-child-dataset) describes. `download` depends on I/O, so it has
two forms. You can override `download(cache_dir)` for a synchronous fetch. Alternatively, you can
define `async download_async(cache_dir)` to fetch artifacts at the same time. Implement only one of
these two forms. The engine always calls the synchronous `download()`. Its default implementation
runs `download_async` to completion. As a result, an async connector needs no event loop code of its
own.

`metadata()` is a concrete method that reads the dataset card. The engine owns storage and calls the
writer after conversion.

- `metadata()` reads and validates the dataset's [`dataset.yaml` card](manifest.md) from disk, through
  `DatasetMetadata.from_yaml`. This method does file I/O. Override it only to point to a different
  card. `metadata().dataset_id` must match the connector's built id.

A connector takes no constructor arguments. Configuration comes from environment variables that
`__init__` reads. `TRaw` is the type of the value that `download` returns. The connector defines it.
It can be any value, for example one small dataclass, a list of file references, or `None`. The
connector is generic over `TRaw`: `class MyConnector(BaseConnector[MySource])`. The engine passes the
value to `compose` unchanged. The base takes it as a positional argument, so a connector can name the
parameter, for example `source` or `recordings`.

If an assumption about your source data, downloads, or parents does not hold, raise
`TimeNetConnectorError` from `timenet.errors`.

---

## Reusing descriptors

Each Signal has exactly one owning Source. Do not attach one Signal to several Sources or Records.
TimeNet rejects that ambiguous ownership.

Signals can share immutable `TimeAxis` and `TimeSeriesSpec` objects. Annotation content can also be
reused. Each call to `annotate()`, and each owner that you build with `annotations=[...]`, creates a
separate occurrence for the owner.

Attach annotations when you build the owner: pass `annotations=[...]` to the dataset, Record, Source,
Signal, or Task. Use `annotate()` only for the cases that
[Attach annotations](data-model/annotations.md#attach-annotations) lists.

`Annotation` and the Task classes are final. To reuse an annotation, keep a constant or write a
builder function, as [Reuse content](data-model/annotations.md#reuse-content) shows. To reuse a
prompt, write a function that builds the Task, as
[Built-in task types](data-model/tasks.md#built-in-task-types) shows.

---

## Flagging unreliable training data

Add the exact tag `do-not-use` to a dataset card when known errors make its tasks
unsuitable for training or evaluation. Explain the problem at the start of the description
and in the connector README. For example, a dataset with incorrect generated answers
can still be useful for inspecting the original release.

```yaml
tags:
  - do-not-use
```

Increase the `dataset_version` when you add the tag. Versions are immutable, so a copy of the
earlier version stays without the tag.

TimeNet preserves the tag in the release manifest. Consumers can check
`metadata.is_do_not_use` before selecting the release. The tag leaves local
inspection and conversion available. It applies to the dataset being selected. Review
derived datasets separately because they may reuse only the signals and replace the
unreliable targets.

Use `has-data-fixes` to document corrections independently. Corrected datasets can be
suitable for training.

---

## Fixing source data

Some source datasets may contain errors in their data. A connector author might decide to keep such
content, or they might choose to drop, edit or relabel the content. In either case these decisions
should be documented both in the dataset card and (potentially in more detail) in the `README.md`
associated with the connector.

A data fix is a change made because the source content is wrong. Converting correct data to TimeF is
not a data fix, even if its structure or format changes.

If the connector fixes data, mark and document the fixes:

1. Add `has-data-fixes` to the `tags` in `dataset.yaml`. Users can then find these datasets with a
   search for the tag.
2. List every fix in `data_fixes` in `dataset.yaml`, with one entry per fix. Cards must have both the
   tag and the list, or neither.

   ```yaml
   tags:
     - has-data-fixes
   data_fixes:
     - Drop 155 weather windows with missing readings encoded as -9999.
     - Drop 56 constant electricity windows.
   ```

3. If the source is a benchmark, state in the `description` that scores are not directly comparable
   with published scores.
4. Add a "Data fixes" section to the `README.md` of the connector. For each fix, give the reason, the
   number of affected rows, an example, and the place where a user finds the original content.

Fix only problems that you found in the pinned source. If another row breaks an assumption of the
connector, raise `TimeNetConnectorError`. Never guess missing values. Keep them null, and declare
them with `MissingValues` on the spec.

The tag and the `data_fixes` of a [child dataset](#compose-a-child-dataset) describe only the fixes of
its own connector. A child that fixes data of its parent has them. A child that only builds on a
parent with fixes does not. Its manifest holds a copy of the parent's card, which lists the fixes of
the parent.

---

## Assigning dataset splits

Use `timenet_connectors.splitting` during conversion to assign source samples to partitions.
Every implementation inherits from `Splitter[T]` and returns `DatasetSplits[T]`. Access partitions
by `Split` name; iteration over the result yields partition names, not positional train/test values.
The splitter keeps the source objects unchanged and preserves their order within each partition.

Preserve official partitions when the source provides them by setting `split` on each task
directly. No splitter is needed:

```python
from timenet.types import Split

record = make_record(sample)
dataset.add_record(record)
task = make_task(sample, record, split=Split.TRAIN)
dataset.add_task(task)
```

Translate source-specific partition names into `Split` values in the connector.

For a dataset without official partitions, explicitly choose a category to balance and a grouping
key that prevents related samples from crossing partitions:

```python
from timenet.types import Split
from timenet_connectors.splitting import StratifiedSplitter

def get_category(sample):
    return sample.category

def get_signal_id(sample):
    return sample.signal_id

splitter = StratifiedSplitter(
    train_folds=4,
    test_folds=1,
    stratify_by=get_category,
    group_by=get_signal_id,
    seed=42,
)
splits = splitter.split(samples)
train_samples = splits[Split.TRAIN]
test_samples = splits[Split.TEST]
print(splits.counts)
```

For three partitions, use `train_folds=8, validation_folds=1, test_folds=1`. Omitted validation is absent,
not an empty placeholder. Each configured count must be a positive integer.

`StratifiedSplitter` uses scikit-learn's
[`StratifiedKFold`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html)
when `group_by` is absent, avoiding the dense group-by-category matrix of the grouped algorithm.
With `group_by`, it uses
[`StratifiedGroupKFold`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html).
The counts directly specify how many folds each partition receives; their sum is the total
number of folds. For example, `train_folds=4, test_folds=1` uses five folds for an approximate 80/20 split;
`train_folds=8, validation_folds=1, test_folds=1` uses ten for 80/10/10. Fold assignment uses a fixed
train/test/validation order. Counts are used as given, without normalization: `train_folds=8, test_folds=2`
uses ten folds, while `train_folds=4, test_folds=1` uses five. Choose counts that the dataset's groups and
categories can support.

Stratification targets the same category proportions in each partition. A group can contain several
categories; all its samples stay together. Without `group_by`, each sample occurrence is independent.
Use the actual leakage boundary for grouping, such as a patient or source recording, rather than a
unique question or window ID. For temporal prediction, choose a time-based strategy instead.

Scikit-learn assigns samples or groups to folds, with `shuffle=True` and the configured seed. The wrapper
encodes category and group keys as scalar labels and maps the returned indices back to the original
samples. It contains no custom allocation or imbalance-scoring algorithm.

Nonempty input needs at least as many distinct groups as folds. Scikit-learn rejects inputs where
every category has fewer samples than folds; a rare category can produce a warning when other
categories have enough samples. The splitter rejects invalid inputs. Empty input returns empty
configured partitions. Sample counts and category proportions remain approximate when groups have
unequal sizes; inspect `splits.counts` and category distributions before publishing.

The same ordered input, callbacks, seed, and scikit-learn version reproduce the assignment; changing
input order or adding samples can change it. No global random state is modified. The connectors
package pins scikit-learn 1.9.1 because its allocation affects persisted dataset contents. Review
generated assignments and version affected datasets when upgrading the splitter implementation.

If the split must not change with a library version, or must reproduce a split that other code
made, a script computes it once and writes the train, validation and test samples to a file beside
the connector. `PrecomputedSplitter.from_file` reads that file and checks that the split was made
from the pinned source file. Each sample must be in exactly one split of the file. The file names a
sample by its position in the samples, or by the key that `key` returns:

```python
from timenet_connectors.splitting import PrecomputedSplitter

def get_series_id(sample):
    return sample.series_id

splitter = PrecomputedSplitter.from_file(
    SPLITS_PATH,
    source_sha256=SOURCE_SHA256,
    key=get_series_id,
)
splits = splitter.split(samples)
```

The file is JSON, compressed with xz when its name ends in `.xz`. It holds `source_sha256`,
`train_keys`, `validation_keys` and `test_keys`. The `opentslm/sleep-cot` and `opentslm/m4-caption` connectors keep the
script that wrote their file, `generate_splits.py`.

When constructing TimeNet tasks, copy the partition name onto each task:

```python
for split_name, samples_in_split in splits.items():
    for sample in samples_in_split:
        record = make_record(sample)
        dataset.add_record(record)
        task = make_task(sample, record, split=split_name)
        dataset.add_task(task)
```

Here `make_record` and `make_task` are the connector's own construction functions. A task refers to
its Record by object, so add the Record to the dataset before the task. Consumers then select stored
assignments through `dataset.get_train()`, `dataset.get_test()`, or `dataset.iter_tasks(split=...)`.
They do not run the splitter again.

TSQA dataset version `1.1.0` introduced stored splits. Version `1.2.0` generates new assignments
with scikit-learn 1.9.1: 80/10/10 train/validation/test using ten folds and seed 42, balanced by
the source `Task` category. Questions sharing identical parsed series values
stay together, regardless of JSON whitespace or integer/float notation. Channel layout is preserved;
a flat univariate series and the same series wrapped in one channel have the same grouping key.
This identifies exact duplicate signals, not overlapping windows or transformed versions of a signal.
These partitions are generated by TimeNet, not published benchmark splits from TSQA's authors.
Existing `1.0.0` and `1.1.0` artifacts stay unchanged. Publish `1.2.0` separately; do not overwrite
previously published splits or change a benchmark's pinned dataset version implicitly.

---

## Discovery and layout

The system finds connectors lazily, by dataset id. There is no central registry to maintain. A
concrete connector lives under `timenet_connectors/datasets/<org>/<name>/`. Use lowercase Python
package names. The package's `__init__.py` exposes `CONNECTOR`. Put `dataset.yaml` and an optional
`requirements.txt` beside it. The build tool imports only the requested connector package. Reusable
bases live under `timenet_connectors/bases/`.

### Connectors in another package

Another installed package can add connectors. Give it a datasets package with the same
`<org>/<name>/` layout, and register it under the `timenet_connectors.datasets` entry-point group:

```toml
[project.entry-points."timenet_connectors.datasets"]
acme = "acme_connectors.datasets"
```

If two packages declare the same dataset id, that dataset fails with an error that names both
connector directories. The other datasets keep working. If the registered module cannot be
imported, every dataset fails with a `TimeNetBuildError` that names the entry point and its package.

Install your package from git or from a local directory. An isolated build installs it again from
that source. It does not use a package index.

To test and type check these connectors, run `timenet-build check <DATASETS_DIR>` from the project of
your package. Set `DATASETS_DIR` to the directory of its datasets package. See
[`timenet-build check`](cli/build.md#check-command).

## Prompt snapshots

Prompt snapshots show how TimeNet renders a few representative tasks of your dataset into prompts. A
reviewer sees them in the pull request: `prompt.md` with the rendered text, and a plot of each
Signal. They are also used as tests: A test fails when the rendered text, the order of the parts, or
a Signal's span or length changes. See [Snapshot a renderer](prompts.md#snapshot-a-renderer) for
what a snapshot holds.

The tests do not run your connector. They render a selection of tasks that a full build froze into a
small fixture. To add snapshots:

1. Build the version in your card: `timenet-build build <org>/<name>`.
2. Pick a few tasks, for example one or two per task type or task family. Add a test to the
   `tests/` folder of your connector, and pass each task's ID in the release with a description of
   why you selected it to the `check_prompt_snapshots` fixture. The description goes into the header
   of the task's `prompt.md`, for a reviewer:

   ```python
   def test_prompt_snapshots(check_prompt_snapshots):
       check_prompt_snapshots(
           {
               12: "Representative task for classification of a short window.",
               1033: "An answer task with a rationale.",
           }
       )
   ```

3. Run the test with `--refresh-prompt-fixture`, for example
   `pytest <connector folder>/tests --refresh-prompt-fixture`. The test reads the listed tasks from the
   build in your local registry (`TIMENET_LOCAL_REGISTRY`, else `~/.timenet/registry`), and writes
   `tests/prompt_fixture/` and `tests/prompt_snapshots/`.
4. Check the generated `prompt.md` files and commit both folders.

`timenet-connectors` installs a pytest plugin that adds the fixture and the flags, so they also work
in a connector package outside the TimeNet repository. `timenet-build check` runs the test with the
other tests of your connector. The parent of the fixture must be the release of the current card, so
a new `dataset_version` fails until you build it and run step 3 again. A change to the listed tasks
also needs step 3. A failed check names every snapshot that differs.

After a change to a renderer, run the test with `--update-prompt-snapshots`. It renders the snapshots
again from the fixture, without a build, and removes the snapshots of tasks that are no longer
listed.

A renderer turns a task into the prompt that a model reads, see [Render tasks into
prompts](prompts.md). The snapshots above use the verbose renderer. It writes every field of a
task, so a reviewer can check that no prompt gives away the answer. A connector can also ship its
own renderer, for example one that reproduces the prompt of a published benchmark. To snapshot
tasks with such a renderer, pass a list of `PromptSnapshot` entries instead of the mapping. Each
entry names a task by its ID in the release, says what it shows, and can name a renderer. An entry
without a renderer uses the verbose one. A task can have several entries, so a reviewer can compare
its prompts:

```python
from timenet_connectors.prompt_snapshots import PromptSnapshot


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        [
            PromptSnapshot(task_id=12, description="A short window."),
            PromptSnapshot(
                task_id=12,
                description="The same task in the exam prompt.",
                renderer=ExamPromptRenderer(
                    signal_renderer=BasicPromptRenderer()
                ),
            ),
        ]
    )
```

Each snapshot goes into `tests/prompt_snapshots/<renderer>/<task id>/`. `<renderer>` is the class
name of the renderer in snake case without `PromptRenderer`, such as `verbose` or `exam` above.

## Dependencies and credentials

A connector declares the libraries its source needs in a `requirements.txt` beside its
`dataset.yaml`. It is a plain pip requirements file:

```text
# Downloads the source dataset from the HuggingFace Hub.
huggingface_hub>=1.1
```

A build runs the connector in an environment built from that file. That environment is layered over
the same `timenet` and `timenet-connectors` that you run (see [Build & publish](build.md)).
A build installs nothing into your own environment. Two connectors that need incompatible libraries
do not collide.

Import those libraries lazily inside the connector anyway. If one is missing, raise a clear error.
That guard keeps `--no-isolation` usable while you write a connector.

List every dependency the connector needs, even one that another connector already names. There are
no shared requirement fragments. If several connectors share one file, an edit to that file can break
a connector that you did not check.

Credentials come from the environment. For the HuggingFace Hub, a token is read from `HF_TOKEN`
automatically (needed only for gated or private sources). Downloaded source files cache under
`<TIMENET_CACHE>/downloads/<dataset_id>`, by default in `~/.cache/timenet` (see
[Settings](client.md#settings)).

A credentialed dataset (a PhysioNet DUA-gated one, for example) declares `access: credentialed`
and an `access_url` on its card. The hosted registry does not serve such data, so it is
build-your-own: get access at the `access_url`, set the provider credential in
the environment (the way `HF_TOKEN` already works), and run `timenet-build build <id>` yourself.
If no other source of the client provides a credentialed dataset, an `open`, `load`, or
`download` from a hosted registry fails instead of serving bytes. The `access_url` is on the card
of the connector.

## Downloading artifacts

`timenet_connectors.download` has two async helpers. Each helper picks the backend from the scheme of
the URL. As a result, a connector never has to branch on `s3://` versus `http(s)://` itself:

- `download_files([Artifact(url, dest), ...])` downloads a list of files. The list can mix schemes freely.
  HTTP entries run at the same time, up to the limit of `max_concurrency`, and share one connection
  pool. S3 entries run one at a time. A single file uses a one-element list.
- `ensure_archive(url, target)` downloads a zip file and extracts it into `target`. This method is
  idempotent. A marker file records success. As a result, a later run reuses the extracted contents
  and skips the download. A successful extraction then deletes the archive.

Each `Artifact` takes optional `headers`, `cookies`, and a `sha256` value to validate the download.
`download_files` also takes batch-level `headers` and `cookies`. These apply to every HTTP request. The
per-artifact values merge over the batch-level values. S3 ignores the headers and cookies. HTTP
downloads use `httpx` and `aiofiles`, both base dependencies. They stream to disk and write
atomically, through a `.part` temporary file. S3 downloads use boto3 and stay synchronous. boto3
already parallelizes the transfer of a single object. Both backends skip an existing destination.

Pin every source file outside the Hub. Use a versioned or commit-pinned URL, never a moving branch
such as `master`, and pass its `sha256`. A mismatch fails the download. A cached file is used again
only while it matches its pin. Google Drive keeps no file revisions, so pin a Drive file by its
hash: `Artifact.from_google_drive(file_id, dest, sha256=...)` requires one, and
`google_drive_download_url(file_id)` gives the URL for `ensure_archive`. `ensure_archive` also takes
a `filename` override, for URLs whose path has no usable name, for example a trailing slash or a
`/download` suffix. Call these helpers from `download_async`:

```python
from timenet_connectors.download import Artifact, ensure_archive, download_files

class MyConnector(BaseConnector[MySource]):
    async def download_async(self, cache_dir):
        await download_files(
            [
                Artifact("https://host/a.csv", cache_dir / "a.csv"),
                Artifact("s3://bucket/b.csv", cache_dir / "b.csv"),
            ],
            # applied to every HTTP request
            headers={"Authorization": "Bearer …"},
        )
        await ensure_archive("https://host/records.zip", cache_dir)
        return MySource(...)  # a lightweight handle to the files in cache_dir
```

An ambient sink reports progress, through `timenet_connectors.download.progress`. The download helpers
emit `DownloadProgress` events, and the `timenet-build` CLI renders these events. As a result,
downloads show progress without a `progress` argument passed through the connector. On a terminal,
the events render as live progress bars, one row per file, that update at the same time. A Hugging Face
Hub download shows as one row for all its files. Piped output
falls back to throttled text lines. The `--quiet` flag silences all output.

Forecasting connectors store each series once and describe windows of it. They pass `ForecastSeries`
objects to `build_forecasting_dataset` from `timenet_connectors.sources.forecasting`. It adds a Record
per series and a `ForecastingTask` per window: the `scope` is the history, at most 512 steps, and the
target is the interval to predict. `BaseGiftEvalForecastConnector` reads the sources of GIFT-Eval Pretrain this
way, so its subclasses only describe the variables.

PhysioNet connectors extend `BasePhysioNetConnector` for WFDB record I/O. They use `ensure_archive` to
pull their database archive.

Hugging Face Hub connectors extend `BaseHuggingFaceConnector`. The base downloads the files in
`SOURCE_FILES`. Its `download` returns a mapping from each part name to its local path. The connector
implements `convert(self, files)` and reads a file as `files["train"]`.

## Example connectors

- `timenet/hello-world` is a synthetic, offline reference connector. It needs no network and produces
  a deterministic dataset for examples and round-trip tests. It covers shared descriptors, windowed
  Signals, annotations, and several task types.
- `chengsenwang/tsqa` is a time-series QA dataset. Each row's series becomes a Signal, and each
  row's question and answer become an `AnswerTask`. It downloads the Hub's parquet conversion of
  the dataset at a pinned commit, through `BaseHuggingFaceConnector`, so its `requirements.txt` names
  `huggingface_hub`.
- `physionet/ptb-xl` is a base dataset without tasks. It holds the PTB-XL recordings with their
  clinical annotations, for children to import from.
- The connector of `physionet/ecg-qa-cot` composes the dataset from `physionet/ptb-xl`. It imports
  the recordings and adds questions with chain-of-thought rationales.

```bash
timenet-build build timenet/hello-world             # offline, synthetic
timenet-build build chengsenwang/tsqa               # live, from the Hub
timenet-build build chengsenwang/tsqa --keep-cache  # keep the raw sources
```

A successful build removes the raw downloads of the dataset, at
`<TIMENET_CACHE>/downloads/<dataset_id>`. To keep them, pass `--keep-cache`, or `keep_cache=True` to
`timenet.build()`. This helps while you write a connector for a large source, because each rebuild
downloads the source again.

Keeping `download` and `convert` apart makes a connector testable offline. `convert` takes the
download result and does not touch the network. A test can therefore pass a small local input or a
synthetic handle directly to `convert()` and skip `download`.

After the build, you can load and inspect a dataset with the SDK. See `examples/load_tsqa.py`. This
example loads a dataset and calls `describe()` to print its identity, its counts, its columns per
spec, and a record preview.

## Compose a child dataset

A child dataset reuses objects of other datasets, its parent releases. Its card declares each
parent release under `parents`, by a parent alias. A parent alias is the name that the child gives
the parent:

```yaml
parents:
  ptbxl: physionet/ptb-xl@1.0.0
```

The connector of a child overrides `compose(raw, context)`. The default `compose` calls
`convert(raw)`. If the card declares parents and the connector does not override `compose`,
the build raises before it opens a parent or downloads anything.

Before the connector runs, the build prepares each parent release in the local registry, as
[Prepare parent releases](build.md#prepare-parent-releases) describes. The engine then opens each
parent as a `TimeFReader` and passes the readers in a `BuildContext`, by parent alias. The connector
copies objects into the child with `dataset.import_from()`:

```python
from timenet.connectors.context import BuildContext
from timenet.dataset import TimeFDataset
from timenet.types.reference_keys import ParentAlias


def compose(self, source, context: BuildContext) -> TimeFDataset:
    dataset = TimeFDataset(metadata=self.metadata())
    ptbxl = context.parents[ParentAlias("ptbxl")]
    # Find parent Records by a key of the source in their metadata.
    selected = [
        record.id
        for record in ptbxl.iter_records(with_annotations=False)
        if record.metadata["ecg_id"] in {1, 2}
    ]
    # Import them by the IDs that the parent gives them.
    imported = dataset.import_from(ptbxl, records=selected)
    for copy in imported.records.values():
        copy.metadata["cohort"] = "selected"
    return dataset
```

[Importing from a parent](timef-dataset.md#importing-from-a-parent) describes what an import copies,
how a later import reuses the copies, and how to remove imported objects.

After `compose` returns, the engine records each declared parent in the dataset: its card and its
lineage. It does this also for a parent that the connector imported nothing from. A connector
therefore does not call `import_from()` only to record a parent. The card of the child keeps the
access that its author declared. The effective access level of the child is the strictest level of
its card and of the cards in its lineage, as [The parent](timef-dataset.md#the-parent) describes.

The copies keep handles to the stored values of the parent. The engine therefore writes the dataset
before it closes the parent readers. A test must do the same. Open the parents with
`open_parents()` from `timenet.engine`. Write the composed dataset inside the `with` block:

```python
from timenet.engine import open_parents, store_dataset
from timenet.registry import LocalRegistry

connector = MyConnector()
with open_parents(connector.metadata(), LocalRegistry(root)) as context:
    dataset = connector.compose(connector.download(cache_dir), context)
    store_dataset(dataset, root)
```

The written child stores no values for the copies. It reads them from the payload sources that its
manifest pins, as [Shared payloads](timef-format.md#shared-payloads) describes.

An import copies every annotation of the parent objects. The child decides which of them it
publishes. For example, a parent can carry an official split as annotations. A child that follows
that split keeps them. A child with a split of its own removes them and adds its own.

---

See the [API reference for `timenet.connectors`](api/timenet.connectors.md) for the full symbol listing.

## Reading source rows

For CSV, JSON arrays, JSON Lines, and Parquet, declare the source fields in a connector-owned
`DataRow` and read each downloaded file during `convert`. This example is from a Hub connector. Its
`files` maps each part name to its local path:

```python
from pydantic import Field
from timenet_connectors.sources.readers import DataRow, ParquetDataReader

class SourceRow(DataRow):
    question: str = Field(alias="Question")
    count: int = Field(alias="Count")

for path in files.values():
    for row in ParquetDataReader(path, SourceRow).iter_rows():
        # Convert row.question and row.count into TimeNet objects.
        ...
```

The row schema controls strictness for decoded JSON and Parquet values; for example, set
`model_config = ConfigDict(strict=True)` to reject coercion. CSV cells are strings and are parsed as
such. The schema forbids unexpected
fields by default; configure it explicitly when the source contains fields the connector does not
use. JSON object keys and Parquet column names must be distinct.

CSV and JSON Lines stream rows; Parquet reads batches. JSON arrays are loaded into memory. Close an
iterator explicitly if leaving it early, for example with `contextlib.closing`. `CsvDataReader` can
check an exact ordered header via `expected_columns=`, and `ParquetDataReader` can read selected
columns with `selected_columns=`.
