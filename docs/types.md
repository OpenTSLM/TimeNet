---
icon: lucide/shapes
description: "Reference for TimeF versions, units, specifications, spans, metadata, and errors."
tags:
  - reference
  - types
---

# Types

TimeF value types live in `timenet.types`. Wire-facing types are Pydantic models; other runtime
objects use typed dataclasses and enums. The full
object model is split across these focused pages:

- [TimeFDataset](timef-dataset.md) covers the complete in-memory hierarchy.
- [Annotations](data-model/annotations.md) covers reusable content and occurrences.
- [Tasks](data-model/tasks.md) covers modelling problems and targets.

This page describes the shared value types used by those objects.

## Version

`Version` is an ordered semantic version with non-negative `major`, `minor`, and `patch` parts.

```python
from timenet.types import Version

version = Version.parse("1.2.3")
assert str(version) == "1.2.3"
assert version > Version(1, 2, 0)
```

## IDs

Records, Signals, and Tasks have a read-only, positive int64 `id` (`EntityId`). When you add the
object to a dataset, the dataset sets the ID. When the reader reads the object back, the reader
sets it. You cannot set an ID. The dataset ID is the exception and stays an `org/name` string.

If an object is not in a dataset, reading its `id` fails.

IDs carry no meaning. Store upstream identifiers in `metadata` or in an annotation. To refer to
another object, use the object itself. For example, a span holds Signal objects.

Only a few APIs use Record IDs:

- `TimeFReader.record_ids()`, and the `record_ids` argument of `iter_records()`,
  `read_task_table()`, and `read_target_table()`.
- `remove_records()` and `edit_version()` in `timenet.dataset.edit`.

IDs are unique per kind within one dataset, and they stay the same across edits. Two datasets can
use the same ID.

Sources, axes, and annotations have no ID. The writer stores equal annotation contents once. Two
annotation contents are equal if the name, the value and its type, the unit, the description, and
the metadata are equal. `0.0` and `-0.0` are not equal. All NaN values are equal. `True`, `1`, and
`1.0` are not equal.

## Units

TimeNet uses one [pint](https://pint.readthedocs.io) registry named `ureg`. Use this registry for
units stored in TimeF objects. A second registry creates units that do not compare reliably with
TimeNet units.

```python
from timenet.types import ureg

millivolts = 5.0 * ureg.millivolt
volts = millivolts.to(ureg.volt)
```

TimeNet serializes unit names and restores them through `ureg`. It does not replace pint's global
application registry during import.

`TimeSeriesSpec.unit_value` is required. Set it to `None` when the source does not establish a
unit. Use `ureg.dimensionless` only when the values have a known dimensionless meaning.

Call `use_as_application_registry()` only when your application pickles bare pint units or
quantities. This call changes process-wide pint state.

```python
from timenet.types import use_as_application_registry

use_as_application_registry()
```

## TimeSeriesSpec

`TimeSeriesSpec` describes one measurement modality. A Signal stores its own identity, display
name, axis, and values. Several Signals can share one specification.

```python
from timenet.types import TimeSeriesSpec, ureg

vibration = TimeSeriesSpec(
    spec_type="vibration",
    name="Vibration",
    unit_value=ureg.standard_gravity,
    dtype="float32",
)
```

| Field | Description |
| --- | --- |
| `spec_type` | Dataset-unique modality tag. |
| `name` | Human-readable modality name. |
| `unit_value` | Physical unit of each value, or `None` when unknown. |
| `dtype` | NumPy scalar dtype, `"str"`, or `"enum"`. |
| `categories` | Allowed labels for an enum specification. |
| `value_shape` | Shape of one timestep, without the time dimension. |
| `dimension_names` | Optional names for every dimension in `value_shape`. |
| `missing` | Why complete timesteps can be missing. `None` forbids missing timesteps. |
| `modality` | Input kind used for Task inference. Defaults to `TIME_SERIES`; also accepts `IMAGE`, `AUDIO`, or `TEXT`. |

The full logical shape is `(n_steps, *value_shape)`. Parquet stores scalar values. Use the Zarr
backend for multidimensional values.

### Missing values

A spec allows no missing timestep unless the connector says why timesteps are missing. It does so
with a `MissingValues` record: one `MissingReason` and an optional description for a reader who
does not know the source.

```python
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec

glucose = TimeSeriesSpec(
    spec_type="glucose",
    name="Interstitial glucose",
    unit_value="mg/dL",
    missing=MissingValues(
        reason=MissingReason.SENSOR_GAP,
        description="The sensor lost contact with the skin.",
    ),
)
```

| Reason | Meaning |
| --- | --- |
| `sensor_gap` | The device recorded nothing for a while. |
| `not_recorded` | The source reported no value for the timestep, although the recording ran. |
| `alignment_padding` | The source aligned several series to one time grid, and this series covers only part of it. |
| `not_applicable` | The quantity has no meaning at the timestep. |
| `redacted` | The source removed the value on purpose. |

Pass `None` for a missing timestep. Arrow stores missingness in a validity bitmap. This keeps a
missing value distinct from a valid floating-point NaN. The writer rejects a null when the spec has
no `missing` record. It records how many timesteps each signal misses, and a reader gets that
number as `Signal.null_count` without loading the values. A consumer reads `spec.missing.reason`
and `Signal.null_count` to decide whether it can fill the gaps, cut them off, or must leave the
series out. `spec.nullable` is `True` exactly when the spec has a `missing` record.

`Signal.to_arrow()` preserves nulls. `Signal.to_numpy()` rejects an array that contains nulls.
The PyTorch adapter also rejects actual nulls, even when the spec allows them. Consumers must
handle missing data before tensor conversion.

Missingness applies to the complete timestep. TimeF rejects a partially missing multidimensional
value.

## Spans

A span identifies one region for an annotation or task. Its type defines both its shape and its
coordinate frame.

| Type | Meaning |
| --- | --- |
| `TimePoint` | One microsecond position on a recording timeline. |
| `TimeInterval` | One half-open time range, `[start_us, end_us)`. |
| `StepPoint` | One ordinal position in a Signal without a clock. |
| `StepInterval` | One half-open ordinal range, `[start, stop)`. |

Task time spans can select Signals through `time_series`, a tuple of Signal objects. Each task span
must identify exactly one input Record. Annotation spans cannot select Signals. The owner of an
annotation sets its scope.

Step spans always name exactly one Signal through `time_series`. The writer stores the IDs of these
Signals. The reader replaces these IDs with the Signals that it reads back.

```python
import numpy as np

from timenet.dataset import OrdinalAxis, RegularAxis, Signal
from timenet.types import StepInterval, TimeInterval, TimePoint

accelerometer = Signal(
    name="Accelerometer",
    spec=vibration,
    time_axis=RegularAxis.from_rate_hz(100),
    data=np.zeros(1000, dtype=np.float32),
)
text_series = Signal(
    name="Transcript",
    spec=TimeSeriesSpec(
        spec_type="token", name="Token", unit_value=None, dtype="str"
    ),
    time_axis=OrdinalAxis(),
    data=["token"] * 200,
)

event = TimePoint.seconds(1.2)
window = TimeInterval.seconds(
    5.0,
    8.0,
    time_series=(accelerometer,),
)
tokens = StepInterval(time_series=text_series, start=132, stop=144)
```

Use `record.time_point()` or `record.time_interval()` to convert wall-clock values through a
Record's known origin. Relative spans also work when its absolute timestamp is unknown.

## DatasetMetadata

`DatasetMetadata` contains the descriptive identity authored in `dataset.yaml`.

| Field | Required | Description |
| --- | --- | --- |
| `dataset_id` | yes | One `org/name` identifier. |
| `dataset_version` | yes | Semantic version of the built TimeNet dataset. |
| `name` | yes | Display name. |
| `description` | yes | Short dataset description. |
| `license` | yes | Known SPDX-style license value, `OTHER`, or `NONE`. |
| `domains` | no | Searchable application domains. See [Domains](#domains). |
| `tags` | no | Searchable free-form labels. Some tags have a fixed meaning. See for example `has-data-fixes` in [Fixing source data](connectors.md#fixing-source-data). |
| `data_fixes` | conditional | Changes to wrong source content, with one entry per fix. Required with the `has-data-fixes` tag. |
| `source_url` | no | Canonical source location. |
| `license_url` | conditional | License text when `license` is `OTHER`. |
| `citation` | no | Citation requested by the source. |
| `access` | no | `OPEN`, `CREDENTIALED`, or `RESTRICTED`. |
| `access_url` | conditional | Access page for non-open data. |

`DatasetMetadata.from_yaml()` validates a card against the packaged JSON Schema.

A card keeps the `access` and the `access_url` that its author declared. An import into a child
dataset does not change them. The effective access level of a dataset is the strictest level of its
own card and of the cards in its `lineage`. `effective_access(metadata, lineage)` in
`timenet.types.access` returns this level. `access_requirements(metadata, lineage)` lists each of
these cards whose `access` is not `OPEN`, with its `access_url`.

## DatasetSchema

`DatasetSchema` is the type summary that TimeNet derives from a populated dataset. Do not author it
by hand. The schema contains:

- one `TimeSeriesSpec` for each measurement modality;
- one `AnnotationDescriptor` for each annotation key and shape;
- the concrete Task classes present in the dataset.

The writer stores this schema in `manifest.json`. The reader uses it to reconstruct the same public
types.

## Enums

The main string enums are:

- `Domain` for application areas such as health, sleep, finance, and general data;
- `License` for supported SPDX-style identifiers;
- `Access` for open, credentialed, and restricted data;
- `TaskType` for the built-in task classes;
- `LocalizationMode` for sparse or exhaustive temporal localization.

They are `StrEnum` values and compare equal to their stored string values.

### Domains

A card declares every domain that a substantial part of its records belongs to.
Finer labels, such as a sensor or a benchmark name, belong in `tags`.

The **Covers** column presents typical examples, and does not claim to be an exhaustive list.

| Value | Covers |
| --- | --- |
| `health` | Human physiology and clinical care. Declare it alongside `cardiology`, `respiratory`, and `sleep`. |
| `cardiology` | The heart: ECG, heart rate, heart sounds. |
| `respiratory` | Breathing and the lungs: respiration, airflow, oxygen saturation, cough. |
| `sleep` | Sleep studies: polysomnography and sleep staging. |
| `activity` | Labeled human activities and daily behavior. Add `motion` when the signals are the movement. |
| `motion` | Movement of a body or object: IMU channels and motion capture. |
| `economics` | Macroeconomic indicators, prices, sales, and demand. |
| `finance` | Asset prices, returns, trading volumes, and exchange rates. |
| `environment` | Weather, climate, air quality, and hydrology. |
| `energy` | Electricity load, generation, power grids, and transformers. |
| `transport` | Transport networks: road traffic, congestion, ridership. Not a vehicle's own machinery. |
| `observability` | Software and IT infrastructure: service metrics and cloud monitoring. |
| `audio` | Recorded sound as content. |
| `industrial` | Machines and industrial processes: condition monitoring, faults, remaining useful life. |
| `general` | Synthetic, demo, or generic data without a stated field. |

## Errors and warnings

TimeNet raises its own exceptions from `timenet.errors`.

| Exception | Meaning |
| --- | --- |
| `TimeNetError` | Base class for TimeNet failures. |
| `TimeNetRegistryError` | A registry cannot complete an operation. |
| `TimeNetUnreachableError` | A request to a registry or its storage failed on the network. The original error is its cause. A `TimeNetRegistryError`. |
| `TimeNetNoCatalogError` | No source of a list or a search has a catalog. The hint names the read of an exact release. A `TimeNetRegistryError`. |
| `TimeNetDatasetNotFoundError` | A dataset ID or version does not exist. |
| `TimeNetVersionUnavailableError` | The installed connector of a dataset builds another version than the requested one. A `TimeNetDatasetNotFoundError` and a `TimeFValidationError`. |
| `TimeNetVersionConflictError` | A registry already holds a release with other files or another card than a copy that would go there. `difference` is `ReleaseDifference.FILES` or `ReleaseDifference.CARD`, from `timenet.errors`, and `registry_location` is the location of that registry. For a publish, the hint asks for a new version. For `timenet-build build --publish-to` before the build, the hint names `--force`. For a copy into the local registry, the hint names the release folder to delete. |
| `TimeFValidationError` | Input violates a TimeF invariant. |
| `TimeFNullValuesError` | Values contain nulls that NumPy cannot hold. A `TimeFValidationError`. |
| `TimeFNotFoundError` | An ID, parent alias, or parent release names nothing in the dataset, or the stored object has another kind. A `TimeFValidationError` and a `LookupError`. |
| `TimeFFormatError` | A stored TimeF artifact is corrupt or unsupported. |
| `TimeNetFileError` | A file of a release is missing, or does not match its manifest record. A `TimeFFormatError`. |
| `TimeNetManifestError` | A stored manifest is not a valid manifest. `where` names the file or the place in a registry, and `detail` names the first problem. `path` is the file, or `None` for a manifest that a registry served. A `TimeFFormatError`. |
| `TimeFFormatVersionError` | A stored manifest or control database has a format version that this TimeNet does not read. `subject` is a `FormatVersionSubject` that names the version, `found` is the stored version, and `oldest_readable` and `newest_readable` are the versions that this TimeNet reads. `where` names the file or the place in a registry, and `path` is the file, or `None` for a file that a registry served. A `TimeFFormatError`. |
| `TimeNetOriginError` | The provenance record of a release in the local registry is not valid. `release` names the release, `path` the file, and `detail` the first problem. A `TimeFFormatError`. |
| `TimeFReaderError` | A reader could not complete a read, e.g. its connection was closed while the read ran. |
| `TimeNetInvalidCardError` | `dataset.yaml` cannot be read or is not a mapping. |
| `TimeNetDuplicateDatasetError` | More than one installed connector declares the same dataset ID. Only that dataset fails. |
| `TimeNetConnectorError` | A connector found that an assumption about its source data, a download, or a parent does not hold. `TimeNetDownloadError` is a `TimeNetConnectorError`. |
| `TimeNetBuildError` | A build failed: the connector build, or the environment that it needs. |
| `TimeNetIsolationError` | An isolated build cannot make its environment, for example because `uv` is missing. A `TimeNetBuildError`. |

Most TimeNet errors come with a `hint`: what you can do about the error.

Pydantic `ValidationError` reports field and schema errors in a dataset card. The error includes the
native field location and details.

`Manifest.model_validate_json()` uses the same error for invalid JSON and invalid fields. A registry
that reads a stored manifest raises `TimeNetManifestError` or `TimeFFormatVersionError` instead.

`TimeFValidationError` also subclasses `ValueError`. Existing input-validation handlers can catch it
without losing the TimeNet-specific error type.

`SpanOutsideWindowWarning` reports a span outside a Signal window when the caller has chosen warning
behavior. It derives from `TimeNetWarning` and `UserWarning`.

`ConnectorCardWarning` reports a connector card that cannot be read. The list of installed
connectors leaves its dataset out, so the card fails only its own dataset.

`CatalogWarning` reports a source without a catalog, which `TimeNet.list()` and
`TimeNet.search()` leave out. Both warnings point at the first line of the call stack outside the
`timenet` package, which is usually your own call.

See the [API reference for `timenet.types`](api/timenet.types.md) for all symbols.
