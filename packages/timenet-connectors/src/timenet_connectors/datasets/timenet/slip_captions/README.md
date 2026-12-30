# SLIP signal captions

`timenet/slip-captions@1.0.0` is a training set derived from the captions of the
[SLIP pretraining corpus](../../leochen085/slip/README.md). Each of the **459,376** training examples
is an `AnswerTask` with one window of signals, a question about named features of the signals and
one answer. There are no validation or test splits. The samples come from `leochen085/slip@2.0.0`.

## How TimeNet derives the questions

The [authors' release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a)
contains a generated description and three paraphrases per window. The description covers a random
selection of channels and features. A model cannot derive this selection from the signals. This
connector reads the claims in `caption0` and groups the retained claims into one task per window.
The question names the channels, features and sample intervals of the answer.

## Data fixes

The counts below refer to claims. A single window can contain several claims. For example,
`caption0` of `train-00000-of-00017:0` reports high noise, a cycle of about 360 samples and
no trend. All three claims are excluded, so this window has no task. The next window also
has a statistical summary, so its task asks only about that summary.

| Claim in the original captions | Number | Use |
| --- | ---: | --- |
| Mean, standard deviation and extrema of a channel | 436,485 | Asked and answered |
| Supported increase or decrease | 654,925 | Asked and answered as a linear trend |
| Sample ranks point the other way | 5,769 | Left out |
| Neither test shows a clear direction | 21,385 | Left out |
| Level of noise | 435,391 | Left out |
| Repeating pattern, or none | 434,600 | Left out |
| No trend | 72,047 | Left out |

- The [upstream generator][generator] removes one sine wave with a period of 360, 480, 720 or 1,440
  samples and calls the rest noise. As a result, 97.4% of noise labels say “high noise”, also
  for clean ECG signals. It detects cycles with the same wave, also in random walks. It says “no
  trend” for a perfect straight line.
- The parent keeps 53,903 windows with no retained claims. Of these, 1,173 lose their last claim
  when the trend checks below are applied. The build stops if the task or exclusion count changes.
- Sample positions start at zero. If several samples have the same extreme value, the answer gives
  one of their positions.
- The answers keep the statistics in the original captions. When computed from the stored
  float32 samples in double precision and rounded to two decimals, 2,517 of the 436,485 summaries
  differ in at least one value. For example, the maximum at sample 1617 in
  `train-00001-of-00017:25902` is −1688.025024, which rounds to −1688.03. The caption gives
  −1688.02. Treat numerical answers as estimates. The reported positions of the minima and
  maxima were checked against the samples and agree in every summary.
- The original captions are not copied to this dataset. The parent has all four captions of each
  window. An unknown feature or channel in a caption stops the build.

The [parent](../../leochen085/slip/README.md) documents which windows and evaluation collections
it excludes. The terms of the contributing datasets still apply.

[generator]: https://github.com/yuc0805/SLIP/blob/3fdfa9b911148a397b4d28a4a20e70a820ed1f3c/data_generator/data_to_attribute.py#L282-L286

### How the connector checks trends

All 682,079 directions in the captions match a least-squares line fitted to the stated interval,
including both endpoints. A single spike can still reverse that line. In Web Traffic window
`train-00003-of-00017:19867`, one day with 2,359,479 views tilts the line upward between samples
560 and 719 even though daily counts generally fall. The question omits this interval and keeps
the statistics and the earlier trend.

For each interval, the connector correlates sample position with both the values (Pearson) and
their ranks (Spearman, using average ranks for ties). It treats a direction as clear when the
absolute correlation exceeds `1.96 / sqrt(n - 2 + 1.96²)` for `n` samples. This is a screening
rule based on a two-sided t statistic. Adjacent samples can be correlated, so the cutoff does
not establish statistical significance.

When the rank trend is clear, the connector keeps the claim only if the directions agree.
Otherwise it requires a clear linear trend. It never flips a label.

## Rendered training examples

Each link shows the complete prompt, signal plots and expected answer.

| Source | Task | Features |
| --- | ---: | --- |
| Web Traffic | [117182](tests/prompt_snapshots/verbose/117182/prompt.md) | Statistics and one trend after excluding a spike-driven trend |
| Capture24 | [288764](tests/prompt_snapshots/verbose/288764/prompt.md) | One of three axes |
| Phyatt | [387812](tests/prompt_snapshots/verbose/387812/prompt.md) | Two EEG channels and the skin response |
| dalia | [459376](tests/prompt_snapshots/verbose/459376/prompt.md) | Two of six channels |

## Local build

```bash
uv run timenet-build build timenet/slip-captions --auto-build --keep-cache
```

```python
from timenet import TimeNet
from timenet.prompts import BasicPromptRenderer, render

with TimeNet().open("timenet/slip-captions@1.0.0") as reader:
    task = next(reader.iter_tasks())
    prompt = render(task, BasicPromptRenderer())
    print(prompt.input)
    print(prompt.target)
```
