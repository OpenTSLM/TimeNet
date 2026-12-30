# SLIP signal captions

`leochen085/slip-captions@1.0.0` is a training set derived from the captions of the
[SLIP pretraining corpus](../slip/README.md). Each of the **460,549** training examples is an
`AnswerTask` with one window of signals, a question about named features of the signals, and one
answer. There are no validation or test splits. The samples are read from `leochen085/slip@2.0.0`.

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
| Increase or decrease over an interval | 682,079 | Asked and answered as a linear trend |
| Level of noise | 435,391 | Left out |
| Repeating pattern, or none | 434,600 | Left out |
| No trend | 72,047 | Left out |

- All 682,079 trend directions agree with the slopes of least-squares lines fitted to the
  stored samples. Each interval includes both ends. The trend can extend beyond that interval.
- The [upstream generator][generator] removes one sine wave with a period of 360, 480, 720 or 1,440
  samples and calls the rest noise. As a result, 97.4% of the noise labels say “high noise”, also
  for clean ECG signals. It detects cycles with the same wave, also in random walks. It says “no
  trend” for a perfect straight line.
- 52,730 windows have no other claims in their caption. They have no task, and they are not part of
  this dataset. The parent keeps them. The build stops if the task or exclusion count changes.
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

The [parent](../slip/README.md) documents the excluded windows and the evaluation collections. The
terms of the contributing datasets still apply.

[generator]: https://github.com/yuc0805/SLIP/blob/3fdfa9b911148a397b4d28a4a20e70a820ed1f3c/data_generator/data_to_attribute.py#L282-L286

## Rendered training examples

Each link shows the complete prompt, signal plots and expected answer.

| Source | Task | Features |
| --- | ---: | --- |
| Web Traffic | [89072](tests/prompt_snapshots/verbose/89072/prompt.md) | Statistics and two trends |
| Capture24 | [289651](tests/prompt_snapshots/verbose/289651/prompt.md) | One of three axes |
| Phyatt | [388977](tests/prompt_snapshots/verbose/388977/prompt.md) | Two EEG channels and the skin response |
| dalia | [460549](tests/prompt_snapshots/verbose/460549/prompt.md) | Two of six channels |

## Local build

```bash
uv run timenet-build build leochen085/slip-captions --auto-build --keep-cache
```

```python
from timenet import TimeNet
from timenet.prompts import BasicPromptRenderer, render

with TimeNet().open("leochen085/slip-captions@1.0.0") as reader:
    task = next(reader.iter_tasks())
    prompt = render(task, BasicPromptRenderer())
    print(prompt.input)
    print(prompt.target)
```
