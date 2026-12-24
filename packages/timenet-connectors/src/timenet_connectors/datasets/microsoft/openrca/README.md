# OpenRCA

`microsoft/openrca@2.0.0` contains all 335 test questions from
[Microsoft OpenRCA](https://github.com/microsoft/OpenRCA). Each question refers to one of the
24 daily recordings in [microsoft/openrca-telemetry@1.0.0](../openrca_telemetry/README.md).
The parent can also be used independently. The child adds the questions, answers, candidate lists,
incident windows and Telecom deployment map. No telemetry values are copied into the child.

## Build locally

Run these commands from the TimeNet checkout. The telemetry needs about 80 GB of free disk space,
as described in its [README](../openrca_telemetry/README.md#build).

```sh
export TIMENET_LOCAL_REGISTRY=/tmp/openrca
uv run timenet-build build microsoft/openrca-telemetry
uv run timenet-build build microsoft/openrca
```

## Inspect a question

Every question has time series in its incident window. The [paper][paper] describes how an
agent can query telemetry to diagnose a failure. `OpenRCAPromptRenderer` lists the tables and
answer format in text. It leaves the observations in the recording. A model given only that
text cannot inspect the evidence.

Give the agent the rendered input and a tool that calls `iter_telemetry` with the recording and
incident window. Keep the task, its targets and its metadata private. The reference answer is
included in each example for review.

- [Bank, task 50](tests/prompt_snapshots/50/prompt.md) asks for two times and components.
- [Market, task 137](tests/prompt_snapshots/137/prompt.md) asks for a component and reason.
- [Telecom, task 285](tests/prompt_snapshots/285/prompt.md) includes the deployment map.

This example reads the 50th question and inspects two CPU series after the components have
been identified. The plot is shown separately from the input. CPU usage alone cannot establish
the cause or onset of a failure.

```python
from itertools import islice
from pathlib import Path

from timenet import TimeNet
from timenet.prompts import render
from timenet_connectors.datasets.microsoft.openrca import (
    OpenRCAPromptRenderer,
)
from timenet_connectors.datasets.microsoft.openrca_telemetry import (
    iter_telemetry,
)

client = TimeNet(sources=[Path("/tmp/openrca")])
with client.open("microsoft/openrca@2.0.0") as reader:
    task = next(islice(reader.iter_tasks(), 49, 50))
    prompt = render(task, OpenRCAPromptRenderer())
    print(prompt.input)
    record, = task.inputs
    incident_window, = (
        a.span for a in task.input_annotations if a.key == "incident_window"
    )
    for component in ("MG02", "Tomcat03"):
        cpu, = iter_telemetry(
            record,
            "metric/metric_container.csv",
            window=incident_window,
            cmdb_id=component,
            kpi_name="OSLinux-CPU_CPU_CPUCpuUtil",
        )
        print(cpu)
```

![Bank task 50, two CPU series from 19:30 to 20:00 local time](bank-cpu.png)

Omit `window` to compute baselines for the full recording. TimeNet uses half-open intervals.
The upstream sampler works in whole seconds and includes the end second. For example, the
19:30 to 20:00 interval ends just before 20:00:01. Six questions end at the recording boundary
and have no extra second. Coverage varies by table. In particular, the Bank service log for the
example above ends before the incident. Metrics and traces remain available.

## Differences from Microsoft's prompt

The questions, the allowed components and reasons, and the requested answer fields are the same as
in the [prompts of Microsoft's agent][prompts]. The rest of the prompt is adapted for TimeNet:

- **Telemetry:** Microsoft lists CSV files with their columns and a sample row, and the agent reads
  them with Python. Here, the prompt names the tables, and the agent reads them with
  `iter_telemetry`.
- **Timestamps:** Microsoft gives the unit of each file. Here, all times are Unix microseconds.
- **System notes:** Microsoft's explanations of the system are shortened. They describe the
  metric tables and when the root cause is a node, a pod or a whole service.
- **Instructions:** Microsoft's agent is told how to diagnose a failure step by step, for example
  which thresholds to compute. These rules are left out.
- **Deployment map:** The Telecom prompt includes the deployment map from the source files.
- **Answer:** The JSON object is the same, but it is returned without any other text.

Scores are therefore not directly comparable with published OpenRCA scores.

## Provenance and scoring

The checksums pin eight CSVs and the Telecom workbook from the [mirror][mirror]. They match
the [original files][archives]. Each system's questions and faults are paired in source order.
Failures in the same half hour are grouped in their original order. Each answer is checked
against the scoring points in `query.csv`. The [official evaluator][scorer] reads the keys
in the order time, component, reason, skipping unrequested fields. Time predictions have a
one-minute tolerance. The allowed components and reasons are taken from the upstream prompts.

The samples in `tests/samples` contain rows 3, 50, 53 and 9 of Bank, row 1 of Market cloudbed-1,
rows 1 and 2 of Market cloudbed-2, row 1 of Telecom and the original deployment workbook.
Rows are numbered from one, excluding the CSV header. Tests use miniature daily recordings
with the same table names so that the prompts can be checked without fetching raw telemetry.
The Bank test also uses four original MG02 CPU readings around the boundaries of task 50.

Data and examples are from Xu et al., *OpenRCA*, ICLR 2025, under [CC BY-NC 4.0][license].
The table layout and the prompt are adapted for TimeNet, as described above.

[paper]: https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf
[mirror]: https://huggingface.co/datasets/tracer-cloud/opensre/tree/07714872ea2cec77c13f9dec17a688e9df9621d1
[archives]: https://drive.google.com/drive/folders/1wGiEnu4OkWrjPxfx5ZTROnU37-5UDoPM
[prompts]: https://github.com/microsoft/OpenRCA/tree/c1bd4af7f635171a1c31cdd567c07d698dff6abc/rca/baseline/rca_agent/prompt
[scorer]: https://github.com/microsoft/OpenRCA/blob/c1bd4af7f635171a1c31cdd567c07d698dff6abc/main/evaluate.py
[license]: https://creativecommons.org/licenses/by-nc/4.0/
