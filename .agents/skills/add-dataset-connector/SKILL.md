---
name: add-dataset-connector
description: Use when adding a new TimeNet dataset connector, i.e. converting an external dataset (from a HuggingFace repo, PhysioNet, or another source given by a link or reference) into the TimeF format. Guides exploring the source, choosing the task type and example-row shape, confirming the plan, then implementing the connector folder that reuses the HuggingFace or PhysioNet base connectors.
---

# Adding a dataset connector

A connector fetches a dataset's raw source and converts it into a `TimeFDataset`. It implements the
`BaseConnector` contract (in the `timenet` package) and lives in `timenet-connectors`. The engine drives
it `download -> convert -> derive_schema -> store_dataset`; `timenet-build build <id>` runs that pipeline and
writes the result into a registry.

Reuse a base connector wherever the source allows: `BaseHuggingFaceConnector` for Hub datasets,
`BasePhysioNetConnector` for PhysioNet/WFDB records. Write a raw `BaseConnector` subclass only when
neither fits.

Read `references/connector-anatomy.md` for the contract, the base-connector APIs, the task types, the
folder layout, and a fully worked example before implementing.

## Workflow

Create one task per step. Do the exploration and design first, get sign-off at the gate, then build.

### 1. Take the input and derive the id
Start from the link or reference the user gives (a HuggingFace dataset URL, a PhysioNet page, etc.).
Derive an `org/name` id: lowercase, hyphens allowed in the leaf. On disk hyphens become underscores, so
`physionet/ecg-qa-cot` maps to `datasets/physionet/ecg_qa_cot/`. The id shape is validated as
`^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$`, and no segment may start with `.`.

### 2. Explore the source structure
Understand the raw data before designing anything:
- Fields/columns and their types; which one holds the series values and how they are encoded (JSON
  list, list-of-lists for multivariate, WFDB record, etc.).
- Series shape: univariate vs multivariate, number of signals, length.
- Sampling rate and physical units (Hz, seconds, mV, dimensionless).
- Labels, questions/answers, rationales, splits, and any per-row metadata.
- Data problems: wrong or missing answers, prompts that do not match their answer, duplicate rows, rows
  in more than one split, data leakage between splits, etc. Count the affected rows and keep an
  example of each problem.

For HuggingFace, inspect columns via the dataset viewer or the datasets-server API, and list the
repo's files at the commit you will pin (`https://huggingface.co/api/datasets/<repo>/refs` gives the
`main` and `refs/convert/parquet` commits; the Hub auto-converts public datasets to parquet on the
latter). For PhysioNet, inspect the archive layout and a WFDB header (`fs`, `sig_len`, `sig_name`).

### 3. Pick the base connector
- Hub dataset: subclass `BaseHuggingFaceConnector`, pass the class keywords `hf_repo`,
  `source_revision` (a commit), and `source_files`, inherit `download`, and implement `convert`
  over the part-to-path mapping. The base fills `source_url` and `source_revision` in the dataset metadata from `HF_REPO` and `SOURCE_REVISION`.
- PhysioNet/WFDB: subclass `BasePhysioNetConnector`, implement `download` (use `ensure_archive` /
  `download_files` from `timenet_connectors.download`) and `convert` (use `_read_header` / `_lead_loader`).
- Neither: subclass `BaseConnector[TRaw]` and implement `download` + `convert` yourself.

Pin every source file outside the Hub. Use a versioned or commit-pinned URL (never a moving branch
such as `master`), and pass its `sha256` to `ensure_archive` / `Artifact`. Compute the digest once
with `curl -fsSL <url> | shasum -a 256`. curl cannot read `s3://`, so for an S3 object use
`aws s3 cp --no-sign-request s3://<bucket>/<key> - | shasum -a 256`.

### 4. Determine the task and sketch an example row
- Choose one built-in `Task` by the *kind of answer* the dataset supervises: `ClassificationTask` (a
  category, whole-record or over a `scope`), `AnswerTask` (free text; a caption without a `prompt`),
  `ScalarPredictionTask` (a number with a unit), `TemporalLocalizationTask` (regions to find),
  `ForecastingTask`, `TSEditingTask`, `TSGenerationTask`, or `TSCorrespondenceTask`. Any of them can carry
  a `rationale`, so a chain-of-thought dataset is not a separate type.
- Sketch one `Record`: its `TimeSeries` signal(s) with their `spec` and `time_axis`;
  the annotations you'll attach; and the task payload. Concrete values, not placeholders.

### 5. HARD GATE: confirm with the user

**STOP. Do not write any connector code yet.** Present, and wait for explicit approval:
- the proposed `org/name` id,
- the source and the base connector you'll reuse,
- the task type,
- a concrete example-row sketch (signals + units + annotations + task payload), and
- each data problem you found, with its row count, an example, and your proposal: fix it, or keep the
  data and state the problem in the card. The user decides what counts as wrong.

Only continue once the user confirms. If they change the task or shape, revise the sketch and re-confirm.

### 6. Implement the connector folder
Create `packages/timenet-connectors/src/timenet_connectors/datasets/<org>/<name>/` with:
- `dataset.yaml`, the dataset card: `yaml_schema_version`, `dataset_id`, `dataset_version`, `name`,
  `description`, `license`, `domains`, `tags`.
- `connector.py`, the `BaseConnector` subclass, ending with a module-level `CONNECTOR = <YourClass>`.
- `__init__.py`, re-exporting `CONNECTOR` (and the class) from `connector.py`.
- `README.md`, required when the connector fixes source data (see below).
- `requirements.txt`, when the connector needs a library outside `timenet-connectors`' core
  dependencies. Import it lazily inside the connector. If it is missing, raise a clear error. A build
  installs it into the environment that the build runs in. The lazy import keeps `--no-isolation`
  usable while you write the connector.

Add the org namespace `__init__.py` if the org is new. Keep `download` I/O-only and `convert` CPU-only
with lazy value loaders (never materialize arrays in `convert`). See the worked example in
`references/connector-anatomy.md`.

Attach annotations when you build the owner: pass `annotations=[Annotation("key", value=value)]` to
`TimeFDataset`, `Record`, `Source`, `Signal`, or the task. Use `annotate()` only when the owner
exists already, or when a task refers to the occurrence that the call returns.

You cannot pass ids. Records, signals, and tasks get a read-only int `id` when you add them to the
dataset. Sources, axes, and annotations have no id. Put upstream identifiers in `Record.metadata`
(for example `{"ecg_id": 17}`) or in an annotation. Refer to other objects by the Python object,
not by an id. A span takes Signal objects, for example
`TimeInterval.seconds(0.0, 1.0, time_series=(signal,))`.

Raise `TimeNetConnectorError` from `timenet.errors` when the source breaks an assumption of the
connector: an unknown code or label, two files that disagree, a value out of range, or a file the
release lacks. Name the file and the row or line in the message. A failed fetch or a wrong checksum
raises `TimeNetDownloadError`, its subclass. Do not raise `TimeFFormatError` or
`TimeFValidationError` for source data: they mean a corrupt TimeF artifact and a broken TimeF
invariant, which TimeNet's own checks report.

If the user approved data fixes at the gate, follow "Fixing source data" in `docs/connectors.md`: add
the `has-data-fixes` tag, and list every fix in `data_fixes` in `dataset.yaml` and in a "Data fixes"
section in `README.md`. Do not add the tag only because a parent dataset has it. Never
guess missing values.

### 7. Verify
- Add a fixture-based test in `<org>/<name>/tests/`, mirroring the one at
  `datasets/chengsenwang/tsqa/tests/test_connector.py`: check in a tiny sample of the raw shape and call
  `convert()` on it directly (no network). The `TIMENET_TESTING` / `TIMENET_ROW_LIMIT` env vars mentioned
  in some docs are **not implemented**, so don't rely on them.
- Run `make connector-check ID=chengsenwang/tsqa` with your card's `dataset_id`. This runs pytest
  and `ty` with the connector's `requirements.txt`. Run it again after changing that file.
  `make sync` only installs workspace dependencies.
- Round-trip end to end: `uv run timenet-build build <id> --local-registry <tmp-dir>`, then
  `with timenet.TimeNet(sources=["<tmp-dir>"]).open("<id>") as reader: reader.read().describe()`.
- Add snapshots for review and offline regression tests.
  1. Select representative examples by their IDs in the built release. Pass a mapping from IDs to
     descriptions that explain why you chose each example.
     - For tasks, use `check_prompt_snapshots` in `tests/test_prompt_snapshots.py`. Pick one or two
       examples per task type. Commit `tests/prompt_fixture/` and `tests/prompt_snapshots/`.
     - For source datasets, including those without tasks, use `check_record_snapshots` in
       `tests/test_record_snapshots.py`. Include a record with annotations when available.
       Commit `tests/record_fixture/` and `tests/record_snapshots/`.
     - A connector can have both kinds of snapshots. They use independent fixtures.
  2. Generate fixtures and snapshots from the build. Repeat when the selected IDs, the
     `dataset_version` or the converted data change.

     ```bash
     TIMENET_LOCAL_REGISTRY=<tmp-dir> \
       uv run pytest <connector folder>/tests --refresh-prompt-fixture
     ```

     If only a renderer or a description changed, regenerate only the snapshots. This reads the
     existing fixture and needs no build:

     ```bash
     uv run pytest <connector folder>/tests --update-prompt-snapshots
     ```

  3. Read every generated `prompt.md` and `record.md` and inspect the plots. Check that prompts
     are complete and do not give away answers. Check record annotations, units and time axes.
     Review the full records for sensitive data before committing them.

  See "Prompt snapshots" in `docs/connectors.md` for more details.
- Before submitting, run `make check`, `make lint-fix`, `make test` and `make test-connectors`.
  State which checks you ran.

## Further reading

`references/connector-anatomy.md` in this skill. Repo docs: `docs/connectors.md` and `docs/build.md`
(design proposal; where they describe a flat-file `datasets/<org>/<name>.py` layout, the real code uses
the folder-package layout above, so follow the code).
