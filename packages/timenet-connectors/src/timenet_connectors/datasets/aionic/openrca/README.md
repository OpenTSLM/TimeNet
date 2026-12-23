# OpenRCA with direct time-series inputs

**Experimental evaluation set.** `aionic/openrca@1.0.0` is Aionic's adaptation of
[Microsoft OpenRCA](https://github.com/microsoft/OpenRCA) for models that accept numeric series
alongside text. All 335 questions belong to the test split. The model receives measurements
directly. It has no tool for requesting more data.

## Inspect the prompts

Each PDF contains every signal and caption from the stored task, the full input text and the
reference answer. The plots use local time and shade the incident. Their vertical scales vary.
The headings, plots and answer preview are for review. The model receives numeric arrays.

| Task | Question | Series |
| --- | --- | ---: |
| [8 · Bank](examples/task-8.pdf) | Identify a component | 114 |
| [50 · Bank](examples/task-50.pdf) | Locate two failures in time and identify their components | 114 |
| [137 · Market, cloudbed 1](examples/task-137.pdf) | Identify the component and the reason | 260 |
| [209 · Market, cloudbed 2](examples/task-209.pdf) | Classify the reason | 246 |
| [289 · Telecom](examples/task-289.pdf) | Predict the time, component and reason | 158 |

## Build and read

Run these commands from the TimeNet checkout. The first build needs space for about 63 GB of
source files, temporary files and the local registry. Existing parent releases can be reused.

```sh
export TIMENET_LOCAL_REGISTRY=/tmp/openrca
uv run timenet-build build microsoft/openrca-telemetry
uv run timenet-build build microsoft/openrca
uv run timenet-build build aionic/openrca
```

Use the task scope when loading a sample. Reading the whole record would expose measurements
after the incident. The basic renderer applies the scope and pairs each signal with its caption.

```python
from pathlib import Path

from timenet import TimeNet
from timenet.prompts import BasicPromptRenderer, SignalPart, render
from timenet.types import AnswerTask

client = TimeNet(sources=[Path("/tmp/openrca")])
with client.open("aionic/openrca@1.0.0") as reader:
    task = reader.get(AnswerTask, 137)
    parts = render(task, BasicPromptRenderer())
    for part in parts.input:
        if isinstance(part, SignalPart):
            times = part.signal.time_offsets_us()
            values = part.signal.to_arrow()
            print(part.caption, len(times), len(values))
        else:
            print(part.text)
```

The example yields 260 series followed by the question and its context. Use `parts.target`
only for scoring. Keep the time offsets with the values. Sampling times differ across series.

## Selection and scoring

The [OpenRCA parent](../../microsoft/openrca/README.md) provides the questions, answers, allowed
labels, Telecom deployment map and incident windows. The child references 3,768 daily signals
across 24 recordings. It imports the selected signals once and sets a time window on each task.
It preserves the parent task ID in `metadata["parent_task_id"]`.

[The selection rules](metrics.py) depend only on the deployment, table and metric name. They
apply to every available component. No ranking or selection uses the failure labels.

- Bank includes service response and success metrics, CPU, memory, disk reads, space usage,
  TCP connections and JVM measurements.
- Market includes service, container and node measurements for both cloudbeds. The original
  container identifiers include the node prefix.
- Telecom includes application measurements, container CPU and memory, host resource use
  and database status, connections, CPU and memory.

The observation window starts up to 30 minutes before the incident. Eleven questions have
less history because the recording starts later. The end follows the parent sampler, including
the final second when available. Signals are clipped independently. Empty series are omitted,
and a window with no incident measurements is rejected. No gaps are filled or values rescaled.
Captions retain the source names. The source does not specify units for every metric.

A single failure with only a component or reason requested becomes a `ClassificationTask`
(27 component questions and 45 reason questions). Score these by exact label match.
The 263 remaining `AnswerTask` examples retain the parent's JSON answers, key order and time
tolerance. Use the [OpenRCA scorer][scorer] and the original scoring points for these answers.

## Limits

The 335 questions cover 298 distinct incident windows. Some share the same evidence.
Each prompt contains 86–260 series and 2,107–15,852 observations. Of 61,123 series across
all prompts, 25,912 are constant within their window. A lack of change can itself be useful.
Some signals end before the incident or start after it begins.

The model cannot inspect logs, traces or metrics outside the selection. Some diagnoses may
be ambiguous. A score measures performance with this evidence and cannot be compared directly
with results from an agent that can inspect a full day of telemetry.

Source data and examples adapted from [Xu et al., OpenRCA, ICLR 2025][paper] under
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

[scorer]: https://github.com/microsoft/OpenRCA/blob/c1bd4af7f635171a1c31cdd567c07d698dff6abc/main/evaluate.py
[paper]: https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf
