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

All eight built-in [task types](data-model/tasks.md#built-in-task-types) can be rendered. Load
tasks from a dataset or register them with `add_task()` before rendering.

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

## Vary the prompt with a seed

A renderer can vary its text from one rendering to the next, for example to shuffle the options of
a label set so that a model does not learn their order. Turn the variation on in the renderer, and
pass `random_seed` to `render()`:

```python
renderer = BasicPromptRenderer(shuffle_options=True)
prompt = render(task, renderer, random_seed=epoch)
```

The seed and the task's ID fix every choice, so one seed for a whole run or epoch gives each task
its own order, and a run with the same seed gives the same orders again. Pass another seed, such as
the next epoch, to get other orders. The choices are the same in any process and on any machine
with the same TimeNet and Python versions.

Task IDs count from 1 in each dataset, so tasks with the same ID in two datasets get the same order
for one seed. If you train on several datasets, put the dataset into the seed, such as
`random_seed=f"{dataset_id}:{epoch}"`.

A setting of `RANDOM`, such as `OptionSettings(marker=OptionMarker.RANDOM)`, draws among the values that
the installed TimeNet has (hence, an upgrade that adds a value can change the draws).

## Default renderers

Choose a renderer based on the information the model needs.

| Renderer | Question |
| --- | --- |
| `BasicPromptRenderer` | The task's own prompt as it is. A classification task then gets its options, one per line, and the number of labels to answer with. The latter can be disabled with `show_options=False`. |
| `VerbosePromptRenderer` | A prompt renderer that passes all available information to the rendered prompt. Useful for checking for information leakage in connector tests. `options=OptionSettings(...)` sets how it displays the classification options. A setting of `RANDOM` lets the seed vary it across tasks. |

If a rationale is present, it is shown first, followed by a blank line. Targets are shown in
task order.

| Task | Input and reply |
| --- | --- |
| Classification and answer | Each label or answer is shown on its own line. Line breaks in labels raise `TimeFValidationError`. If no label of a multi-label task applies, the reply is `None`, and the answer instruction says so. If the label set has its own label for this, which is `None` or `None of the above` in upper or lower case, the renderers add neither. The task must then have that label as its target. |
| Scalar prediction | The reply contains the expected values. Quantity and unit are shown where available. In basic prompts, they are used to form a question if the task has no prompt. |
| Temporal localization | Points and intervals are shown in seconds or steps. Interval ends are excluded. If the input has more than one channel, an event on some of them starts with their names, such as `x: 1-2 s`. Target annotations are shown with their keys and spans, such as `shake (1-2 s)`. If an exhaustive task has no target, the reply is `No events`. A sparse task without a target raises `TimeFValidationError`. In verbose prompts, an instruction after the question says how to write the events. It asks for names only if the task has target annotations. If some tasks of a dataset have no event, give the events of all its tasks as `targets`, or this instruction tells the two apart. It can be disabled with `render_answer_instructions=False`. |
| Forecasting | The expected signals are shown in full in the reply. Points and intervals are shown as for temporal localization. |
| Editing and generation | The expected signals are shown in full in the reply. |
| Correspondence | Candidates are shown in task order. Each reply names the match by candidate number, starting at 1. Signal matches also give the channel name. In basic prompts, the caption of each candidate signal names it in the same way, such as `Candidate 2, channel x`. |

Set `candidate_records` on correspondence tasks before rendering. Rendering raises
`TimeFValidationError` if the list is empty.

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
`age_band: 38-52`. The basic renderer does not write the span, and the verbose renderer does.

Some task types supply extra fields through subclasses of `TaskInputView`.

| Input view | Extra fields |
| --- | --- |
| `ClassificationInputView` | `label_set` |
| `ScalarPredictionInputView` | `target_name`, `unit` |
| `TemporalLocalizationInputView` | `mode`, `named_events` |
| `TSCorrespondenceInputView` | `candidates` |

The `TaskTargetView` provides the input view, an optional rationale, and the targets in task order.
Targets can be text, booleans, numbers, annotations, spans, candidate matches, records, or signals.
For labels and text answers, use `text_targets_or_raise()`. A target of any other type raises
`TimeFValidationError`.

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
`render_target_prompt()`. Each method gets a view and a `RenderContext`, and returns a
`PromptBuilder` with text and Signals. This renderer shows each Signal, then asks with the options
of a classification task, or with the prompt of an answer task:

```python
from timenet.prompts import (
    PromptBuilder,
    PromptRenderer,
    RenderContext,
)
from timenet.prompts.views import (
    ClassificationInputView,
    TaskInputView,
    TaskTargetView,
)


class Short(PromptRenderer):
    def render_input_prompt(
        self, task: TaskInputView, ctx: RenderContext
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
        self, task: TaskTargetView, ctx: RenderContext
    ) -> PromptBuilder:
        return PromptBuilder().add_text(", ".join(task.text_targets_or_raise()))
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

### Vary the text

A renderer that varies its text draws from the context. `ctx.rng(stream)` returns a new
`random.Random` for the seed, the task and the stream. This renderer lists the options of a
classification task with keys in a style that the seed picks, and replies with the keys of the
targets in the same style.

```python
import string


def key_styles(count: int) -> list[list[str]]:
    styles = [[str(number) for number in range(1, count + 1)]]
    if count <= len(string.ascii_uppercase):
        styles.append(list(string.ascii_uppercase[:count]))
        styles.append(list(string.ascii_lowercase[:count]))
    return styles


class KeyedPromptRenderer(PromptRenderer):
    def keys(self, labels, ctx: RenderContext) -> dict[str, str]:
        style = ctx.rng("key_style").choice(key_styles(len(labels)))
        return {label.name: key for label, key in zip(labels, style)}

    def render_input_prompt(
        self, task: TaskInputView, ctx: RenderContext
    ) -> PromptBuilder:
        assert isinstance(task, ClassificationInputView)
        keys = self.keys(task.label_set.labels, ctx)
        prompt = PromptBuilder().add_text("Which label matches?")
        return prompt.add_text(
            *(f"{key}: {name}" for name, key in keys.items())
        )

    def render_target_prompt(
        self, task: TaskTargetView, ctx: RenderContext
    ) -> PromptBuilder:
        assert isinstance(task.input_view, ClassificationInputView)
        keys = self.keys(task.input_view.label_set.labels, ctx)
        labels = task.text_targets_or_raise()
        return PromptBuilder().add_text(*(keys[t] for t in labels))
```

Follow these rules, so that the same seed always gives the same text:

1. Draw only from `ctx.rng(stream)`, with the context that `render()` passes. A context that you
   build or copy has no task ID, and `ctx.rng()` raises.
2. Make each variation a setting of the renderer, such as `shuffle_options=True` or a setting that
   the seed picks per task. Show every setting in `repr()`, and log `repr(renderer)`, your seed
   scheme and the TimeNet version with a run.
3. Name a stream after what it decides, such as `"options"`. Call `ctx.rng(stream)` once per stream
   and keep the generator, because a second call starts over.
4. Draw a choice that the input and the reply share from the same stream in both methods, once at
   the start of each method.
5. Give a helper a `random.Random`, as `shuffle_label_set(label_set, rng)` does, and the context
   only if it needs several streams.

## Snapshot a renderer

A prompt snapshot shows what a renderer makes of a task. It is a folder with `prompt.md` and one SVG
plot per Signal that the Markdown links to. In `prompt.md`, each text part is a code block, and each
Signal part is its plot. An HTML comment above the plot names the Signal, its span and its number of
values. GitHub shows the Markdown with the plots in a pull request, and it shows a changed
plot side by side with the old one.

`write_prompt_snapshot()` renders a task and writes its folder. Use it to look at the output of a
renderer while you write it:

```python
from pathlib import Path

from timenet.testing import write_prompt_snapshot

write_prompt_snapshot(task, Short(), Path("snapshots/short/12"))
```

`assert_prompt_snapshot()` checks a committed snapshot in a test. It compares `prompt.md`, and it
fails with a diff when the rendered text, the order of the parts, or a Signal's span or length
changed. It also fails when a linked plot is missing, a plot is not linked, or an SVG differs from
the committed file. A new matplotlib version can change the SVG files, so update the snapshots after
an upgrade. With `update=True`, it writes the folder instead. The pytest plugin
`timenet.testing.pytest_plugin` adds the fixture `update_prompt_snapshots`, which is true when
pytest runs with `--update-prompt-snapshots`. Load it in your `conftest.py` with
`pytest_plugins = ["timenet.testing.pytest_plugin"]`:

```python
def test_short_renderer(task, update_prompt_snapshots):
    assert_prompt_snapshot(
        task,
        Short(),
        Path("snapshots/short/12"),
        update=update_prompt_snapshots,
    )
```
