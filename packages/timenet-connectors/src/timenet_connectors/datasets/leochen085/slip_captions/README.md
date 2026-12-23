# SLIP signal captions

`leochen085/slip-captions@1.0.0` is a modified training set derived from the
[SLIP pretraining corpus](../slip/README.md). Each of the **513,279** training examples
is an `AnswerTask` with one window of signals as input and one text answer. There are no
validation or test splits. The signals are read from `leochen085/slip@2.0.0`.

## What changed

The [authors' release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a)
contains a generated description and three paraphrases per window. This connector uses
`caption0` once. The original texts remain available as record annotations. None of the four
texts is shown in the prompt.

There are 425,189 distinct answers. Different signals can share an answer, especially when
the description covers only noise and cycle detection. A caption cannot reliably identify
a unique window for retrieval.

- The question names the source and lists the channels in display order for multichannel
  windows. The answer can describe a subset of those channels.
- The answer omits the dataset introduction, reported sampling rate and contextual claims
  about the subject or activity. The signal descriptions are rewritten from the upstream
  templates. The statistics, trend bounds and channel references
  are preserved. Unknown features fail the build.
- Sample positions start at zero. Both endpoints of a trend are included. A rising trend
  describes a positive fitted slope, even if the last observation is below the first.
- The [upstream code][seasonal] rounds each detected frequency to one of four values.
  It reports a period of 360, 480, 720 or 1,440 samples, even for ECG and motion signals.
  In 185,983 windows the answer keeps the detection and omits the period. Noise levels and
  cycle detections are estimates. The caption can omit features visible in the plot.
- The [48 excluded windows](constant_windows.json) contain only zeros. Of those, 37 have
  undefined statistics in the original text. The parent keeps all 48. Each exclusion is
  checked against its original row and samples before the records are imported.

[seasonal]: https://github.com/yuc0805/SLIP/blob/3fdfa9b911148a397b4d28a4a20e70a820ed1f3c/data_generator/data_to_attribute.py#L282-L286

One TDBrain noise label depends on rounding. For `train-00002-of-00017:2633`, the ratio of
residual standard deviation to the 5th–95th percentile range is 0.19999994 with float32
percentiles and 0.20000023 with float64 percentiles. The threshold is 0.2. The answer keeps
the published label of moderate noise.

The parent documents the other exclusions, including ChatTS, incomplete Dalia windows and
the evaluation collections. The terms of the contributing datasets still apply.

## Rendered training examples

Each link shows the complete prompt, signal plots and expected answer.

| Source | Task | Features |
| --- | ---: | --- |
| BIDMC32HR | [1](tests/prompt_snapshots/verbose/1/prompt.md) | Noise and cycle detection |
| Web Traffic | [99000](tests/prompt_snapshots/verbose/99000/prompt.md) | Extrema and trends |
| Capture24 | [319246](tests/prompt_snapshots/verbose/319246/prompt.md) | Three axes |
| Mendeley | [368683](tests/prompt_snapshots/verbose/368683/prompt.md) | Skin response and ECG |
| Phyatt | [438168](tests/prompt_snapshots/verbose/438168/prompt.md) | EEG and skin response |
| Dalia | [513279](tests/prompt_snapshots/verbose/513279/prompt.md) | Six channels |

## Local build

```bash
uv run timenet-build build leochen085/slip-captions --auto-build --keep-cache
```

```python
from timenet import TimeNet
from timenet.prompts import BasicPromptRenderer, render
from timenet.types import AnswerTask

with TimeNet().open("leochen085/slip-captions@1.0.0") as reader:
    task = reader.get(AnswerTask, 99000)
    prompt = render(task, BasicPromptRenderer())
    print(prompt.input)
    print(prompt.target)
```
