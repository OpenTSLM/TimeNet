# OpenRCA daily telemetry

`microsoft/openrca-telemetry@1.0.0` contains the 24 daily recordings used by
[OpenRCA](https://github.com/microsoft/OpenRCA). It has no questions, incident labels or splits.
The [paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf)
describes the telemetry and its CC BY-NC 4.0 license in Appendix A.

This release uses 134 CSV files from the [pinned mirror][mirror]. The file sizes and ZIP
checksums match the [original archives][archives]. Each build checks a SHA-256 digest for every
file. Only dates with benchmark questions are included. Market's two cloudbeds have separate
recordings even on the same calendar date.

## Build

```sh
uv run timenet-build build microsoft/openrca-telemetry
```

Allow about 80 GB of free disk space. The source files take 63 GB, the temporary files roughly
10 GB and the finished release 6 GB. The temporary files are deleted when the build ends.

The source files are sorted before they are converted. Metric files mix the samples of all
components and metrics, and some log and trace rows are out of time order. The largest files are
almost 4 GB, so the connector sorts them with DuckDB, which moves data to disk when memory runs
low. Each sorted file is stored as temporary Parquet. There, each metric series and each batch of
events is one range of rows, which is read only when the release is written.

## Read one metric

Each top-level source names a table. Its children identify a component and metric, a service
with several measurements, or a batch of time-ordered events. To see the available identifiers,
inspect the child sources' metadata. The helper reads only matching groups.

```python
from timenet import TimeNet
from timenet_connectors.datasets.microsoft.openrca_telemetry import (
    iter_telemetry,
)

with TimeNet().open("microsoft/openrca-telemetry@1.0.0") as reader:
    day = next(reader.iter_records())
    cpu, = iter_telemetry(
        day,
        "metric/metric_container.csv",
        cmdb_id="MG02",
        kpi_name="OSLinux-CPU_CPU_CPUCpuUtil",
    )
```

The example returns an Arrow table with one row per sample. Values keep their source units.
Logs and traces retain their fields, including string IDs and empty strings. The columns in each
event batch share the same timeline. Ties keep their original row order. For large event tables,
iterate over the batches and pass a record-relative `TimeInterval` as `window` when appropriate.

## Time and coverage

The recording date uses Asia/Shanghai time. The time origin is local midnight or the earliest
sample when the file starts earlier. The helper returns absolute Unix microseconds in `unix_us`.
The original timestamp unit is recorded as `timestamp_factor_to_us` on each table. Bank traces
use milliseconds except on March 23–25, when they use seconds. Some files extend beyond their
calendar day. Bank logs on March 4 end at 19:06:31, before six incident windows. No observations
are added to cover gaps. Some Telecom service metrics have a blank `bomc_id`. Their component,
name and item ID remain available.

[mirror]: https://huggingface.co/datasets/tracer-cloud/opensre/tree/07714872ea2cec77c13f9dec17a688e9df9621d1
[archives]: https://drive.google.com/drive/folders/1wGiEnu4OkWrjPxfx5ZTROnU37-5UDoPM
