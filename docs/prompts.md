---
icon: lucide/message-square-text
description: "Render a TimeNet task into the text and Signals that a model receives."
tags:
  - usage
  - prompts
---

# Render tasks into prompts

Prompt rendering turns a [Task](data-model/tasks.md) into ordered text and Signal parts for a
model's input and expected reply. Each model then turns the parts into its own format, for example
with its chat template.

Prompt renderers currently support `ClassificationTask` and `AnswerTask`. Other task types fail with
a `TimeFValidationError`. The task must also be in a dataset: a task that you load, or one that you
add with `add_task()`. The view relies on the checks that the dataset runs when it adds a task.

## Render a task

A renderer has two functions: one for the input and one for the expected reply. `render()` renders
both sections. For training, use both. For inference, use only `prompt.input`: its parts never hold
the targets or the rationale.

```python
import timenet
from timenet.prompts import BasicPromptRenderer, TextPart, render
from timenet.types import ClassificationTask

client = timenet.TimeNet(sources=[".timenet-registry"])
dataset = client.load("timenet/hello-world")
task = dataset.tasks_of(ClassificationTask)[0]

prompt = render(task, BasicPromptRenderer())
for part in prompt.input:
    if isinstance(part, TextPart):
        print(part.text)
    else:
        print(f"[signal {part.signal.name}, {part.signal.n_values} values]")
print(prompt.target)
```

The renderer returns two kinds of parts:

| Part | Content |
| --- | --- |
| `TextPart` | Text |
| `SignalPart` | One Signal's scoped data, as a Signal, with an optional `caption`: text that belongs to the Signal, such as the selected annotations on its Signal |

## Write Signals as text

A model without a time-series encoder reads the values as text. Pass
`signal_formatter=SignalTextFormatter()` to `render()`. Each Signal then becomes
a list of its values in the text, such as `[0.4973, 0.1671, null]`, after its caption:

```python
from timenet.prompts import SignalTextFormatter, render

prompt = render(
    task,
    BasicPromptRenderer(),
    signal_formatter=SignalTextFormatter(significant_digits=4),
)
```

## Shuffle the options

Pass `shuffle_seed` to `render()` to shuffle the labels of label sets, so
that a model does not learn their order. The seed and the task's ID fix the order, so a run with the
same seed gives the same order. Pass another seed, such as the epoch, to get another order.

```python
prompt = render(task, BasicPromptRenderer(), shuffle_seed=epoch)
```

A prompt of the task's own that lists the options keeps its order.

## Default renderers

TimeNet has default renderers for classification and answer tasks. Your code chooses the renderer.

| Renderer | Question |
| --- | --- |
| `BasicPromptRenderer` | The task's own prompt as it is. Without one, a classification task gets "Which label matches the input?" with the options on one line, and an answer task gets no question after its input. |

The renderers reply with the rationale and an empty line, if the task has a rationale, then one
label or answer per line. A label with a line break fails with a `TimeFValidationError`, because it
would read as two labels.

The renderers are part of TimeNet, so the TimeNet version fixes their text. Log `repr(renderer)`,
which shows the renderer's class and settings, and the installed TimeNet version with a training
run, so that you know which text the model saw. Pin your TimeNet version if you need fixed prompts.

## What a renderer sees

A renderer never sees the task. It sees a view that TimeNet builds from the task, and the view holds
only plain values and frozen core types. The view types are in `timenet.prompts.views`. The input
view has these fields:

| Field | Content |
| --- | --- |
| `scope` | A `TimeIntervalView` for a time scope, a `StepIntervalView` for a scope in steps, or `None` without a scope |
| `input_records` | One entry for each input Record, in the task's order |
| `record.sources` | The top-level Sources that have a Signal in the scope, themselves or below them. Each has `name`, `signals`, `child_sources` and `annotations`: the selected input annotations on the Source |
| `record.signals` | The Signals of all Sources of the Record, depth first |
| `signal` | `scoped_signal`, the Signal cut to the scope and stripped of annotations and metadata, and `annotations`. Properties read the scoped Signal: `name`, `spec` (its `TimeSeriesSpec`: quantity, unit as a `pint.Unit`, dtype and categories), `n_values`, `time_axis`, `sampling_rate_hz`, and `span`, a `TimeIntervalView` of where the values lie, or `None` for an ordinal Signal |
| `record.annotations` | The selected input annotations on the Record, and on its Sources and Signals that are not in the scope |
| `dataset_annotations` | The selected input annotations of the dataset |
| `prompt` | The task's own prompt, or empty |
| `label_set` | Only for a classification task: `name`, `description`, `multi_label` and `labels`, each with `name` and `description` |

Each entry of `annotations` and `dataset_annotations` is an `AnnotationView` of one selected
annotation: its `key` and `value`, and its `unit` and `description`. The `value` is the annotation's
text, a tuple with the items of a text list, a number, or `None` for a marker. `span` is a
`TimePointView` or a `TimeIntervalView`, cut to the task's time scope, or `None` without a span.
The interval views store microseconds since the Record's origin, and their `_s` properties give
seconds. A selected annotation outside the scope fails with a `TimeFValidationError`.
The view holds raw values only, so the renderer decides what to write and how, for example
`age_band: 38-52`. The basic renderer does not write the span.

The input view of a classification task is a `ClassificationInputView`, which adds `label_set`. The
input view of an answer task is an `AnswerInputView`. Both extend `TaskInputView`, which holds the
fields above. The target view, a `TaskTargetView`, holds the `input_view`, the `targets`, the labels
or the answers, and the `rationale`.

The view leaves out what a model must not see:

- Annotations that the task does not select in `input_annotations`. In many datasets, the
  annotations on a Source hold the answers.
- The split and IDs.
- All metadata: of Records, Sources, Signals, annotations and the task. Metadata holds provenance
  and identifiers, such as a serial number, so it is never model input. A fact that a model may
  see, such as the placement of a sensor, belongs in an annotation that the task selects.

A Signal part holds a stripped copy of the Signal: the values in the scope, without annotations or
metadata. Its times stay on the Record's timeline, and so do the annotation spans. A renderer
decides whether to show them. Whether a model may know the time is a choice of the dataset, not of
the view.

## Write a renderer

Subclass `PromptRenderer` and override `render_input_prompt()` and
`render_target_prompt()`. Each method gets a view and returns a `PromptBuilder` with text and
Signals. This renderer shows each Signal, then asks with the options of a classification
task, or with the prompt of an answer task:

```python
from timenet.prompts import PromptBuilder, PromptRenderer
from timenet.prompts.views import (
    ClassificationInputView,
    TaskInputView,
    TaskTargetView,
)


class Short(PromptRenderer):
    def render_input_prompt(
        self, task: TaskInputView
    ) -> PromptBuilder:
        prompt = PromptBuilder()
        for record in task.input_records:
            for signal in record.signals:
                prompt.add_signal(signal)
        if isinstance(task, ClassificationInputView):
            labels = task.label_set.labels
            names = ", ".join(label.name for label in labels)
            prompt.add_text(f"Pick one: {names}.")
        elif task.prompt is not None:
            prompt.add_text(task.prompt)
        return prompt

    def render_target_prompt(
        self, task: TaskTargetView
    ) -> PromptBuilder:
        return PromptBuilder().add_text(", ".join(task.targets))
```

Pass an instance, such as `render(task, Short())`.

`PromptBuilder` has two methods. Both return the builder, so calls can be chained:

- `add_text(*lines)` adds lines of text. All lines between two Signals become one `TextPart`, joined
  with line breaks and kept as written, blank lines and spaces too.
- `add_signal(signal, caption=None)` adds the scoped data of a Signal of the view, its
  `scoped_signal`, as a `SignalPart` with the caption.

`render_input_prompt()` gets a `TaskInputView`, which has no `targets` or `rationale`, so it cannot
reach the answer. `render_target_prompt()` gets a `TaskTargetView`, which holds the input view and
both. Check the type of the input view to handle each task type, as the example does.

## Snapshot a renderer

A prompt snapshot shows what a renderer makes of a task. It is a folder with `prompt.md` and one
plot per Signal that the Markdown links to. In `prompt.md`, each text part is a code block, and each
Signal part is its plot. An HTML comment above the plot names the Signal's Record, Source, span and
number of values. GitHub shows the Markdown with the plots in a pull request, and it shows a changed
plot side by side with the old one.

`write_prompt_snapshot()` renders a task and writes its folder. Use it to look at the output of a
renderer while you write it:

```python
from pathlib import Path

from timenet.prompts import write_prompt_snapshot

write_prompt_snapshot(task, Short(), Path("snapshots/short/12"))
```

`assert_prompt_snapshot()` checks a committed snapshot in a test. It compares `prompt.md`, and it
fails with a diff when the rendered text, the order of the parts, or a Signal's span or length
changed. It does not compare the plots, but it fails when a linked plot is missing or a plot is not
linked. With `update=True`, it writes the folder instead. In the TimeNet repository, the fixture
`update_prompt_snapshots` is true when pytest runs with `--update-prompt-snapshots`:

```python
def test_short_renderer(task, update_prompt_snapshots):
    assert_prompt_snapshot(
        task,
        Short(),
        Path("snapshots/short/12"),
        update=update_prompt_snapshots,
    )
```

The plots are SVG files by default. Pass `plot_format="png"` to both functions for PNG files at
100 dpi. SVG is text, and git stores it in about a sixth of the space of a PNG. But GitHub counts
each line of an SVG as a changed line, and some tools, such as Linear, do not show SVG images. When
the format changes, the update removes the plots of the old format.

The plots need matplotlib, from the extra `timenet[plot]`. A Signal that holds text, categories, or
more than one value dimension, such as an image, gets a line in `prompt.md` instead of a plot. A
long Signal plots the minimum and maximum of 1,000 buckets, so that spikes stay visible. A carriage
return in the text shows as `␍`, so that `prompt.md` holds only line feeds.

The built-in renderers have snapshots in `packages/timenet/tests/prompts/snapshots/`. A change to a
renderer updates them in the same pull request, so that review shows how the text changed.
