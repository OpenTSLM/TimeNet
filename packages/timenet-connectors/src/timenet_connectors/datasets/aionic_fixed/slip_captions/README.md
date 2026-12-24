# SLIP signal captions — Aionic curated edition

`aionic-fixed/slip-captions@1.0.0` is a training set derived from the captions of the
[SLIP pretraining corpus](../slip/README.md). Each of the **460,549** training examples is an
`AnswerTask` with one window of signals, a question about named features of the signals, and one
answer. There are no validation or test splits. The samples are read from `aionic-fixed/slip@1.0.0`.

## What changed

The [authors' release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a)
contains a generated description and three paraphrases per window. The description covers a random
selection of channels and features. A model cannot derive this selection from the signals. This
connector reads the claims in `caption0` and turns each kept claim into a question and an answer.
The question names the channels, features and sample intervals of the answer.

| Claim in the original captions | Number | Use |
| --- | ---: | --- |
| Mean, standard deviation and extrema of a channel | 436,485 | Asked and answered |
| Increase or decrease over an interval | 682,079 | Asked and answered as a linear trend |
| Level of noise | 435,391 | Left out |
| Repeating pattern, or none | 434,600 | Left out |
| No trend | 72,047 | Left out |

- The kept claims agree with the samples. The direction of a trend is the sign of the slope of a
  least-squares line. Both ends of the interval belong to it. The full extent of a trend can be
  larger than the interval.
- The [upstream generator][generator] removes one sine wave with a period of 360, 480, 720 or 1,440
  samples and calls the rest noise. As a result, 97.4% of the noise labels say “high noise”, also
  for clean ECG signals. It detects cycles with the same wave, also in random walks. It says “no
  trend” for a perfect straight line.
- 52,730 windows have no other claims in their caption. They have no task, and they are not part of
  this dataset. The parent keeps them. The build logs this number.
- Sample positions start at zero. If several samples have the same extreme value, the answer gives
  one of their positions.
- Statistics are rounded to two decimals, as in the original captions. A standard deviation of 0.00
  can therefore belong to a signal that is not constant.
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
uv run timenet-build build aionic-fixed/slip-captions --auto-build --keep-cache
```

```python
from timenet import TimeNet
from timenet.prompts import BasicPromptRenderer, render

with TimeNet().open("aionic-fixed/slip-captions@1.0.0") as reader:
    task = next(reader.iter_tasks())
    prompt = render(task, BasicPromptRenderer())
    print(prompt.input)
    print(prompt.target)
```
