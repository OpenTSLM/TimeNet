# ChatTS — Aionic curated edition

**Aionic publishes `aionic/chatts@1.0.0` for training only.** We selected questions from the
[ChatTS training files][data] described in the [ChatTS paper][paper]. We removed known sources
of error and kept the original samples and answer text. Generated answers can still contain
incorrect calculations, descriptions or speculative explanations.

| Source file | Source rows | Training questions kept |
| --- | ---: | ---: |
| `align_256` | 105,035 | 89,405 |
| `align_random` | 105,085 | 89,508 |
| `sft` | 44,802 | 20,772 |
| `ift` | 6,373 | 0 |
| `dev` | 1,000 | 0 |
| Total | 262,295 | 199,685 |

## What Aionic excluded

All 1,000 development rows also appear in `align_random`. Their training copies remain eligible.
Do not use the upstream development set to evaluate a model trained on this edition.
All 6,373 instruction-following prompts in `ift` state twice the actual sample count.

We applied the following rules in order to the other three files. Line numbers start at one.

1. We dropped 31,490 rows where an answer states “the length of the time series is” followed
   by a count that matches none of the input series.
2. We dropped all 5,002 supervised fine-tuning (`sft`) comparisons with a “modified version”.
   For example, line 1,468 says a spike was lost. Both arrays contain it around index 263.
3. We dropped 18,255 more `sft` rows using a [word list](connector.py) applied to the question
   after the last series and to the answer. It covers thresholds, extrema, context and vertical
   shifts. For example, line 1 says that −8.51 is below −10. These filters also discard valid
   questions and can miss errors expressed in different words.
4. Across all three files, we dropped 318 rows where identical questions on identical ordered
   signals have different answers, including paraphrases. We kept the first occurrence of each
   remaining question and dropped 172 exact repeats.

A file checksum mismatch, malformed sample, empty answer or mismatch between the prompt and the
number or lengths of its series stops the build.

## How to read an example

Questions share 25,012 recordings with 56,807 synthetic series. The horizontal axis counts
samples. There is no common sampling rate or physical unit. Each task records the source folder
in `source_config` and the line in its `train.jsonl` file in `source_line`. Each recording stores
a SHA-256 digest of the ordered channel lengths and float64 samples.

The stored question uses `[s01]`, `[s02]` and so on in place of the original `<ts><ts/>`
markers. The basic renderer lists the named signals separately. To place each signal where
its marker appeared, use the connector renderer.

```python
from timenet import TimeNet
from timenet.prompts import render
from timenet_connectors.datasets.aionic.chatts import ChatTSPromptRenderer

with TimeNet().open("aionic/chatts@1.0.0") as reader:
    task = next(reader.iter_tasks())
    prompt = render(task, ChatTSPromptRenderer())
```

See the rendered [single series](tests/prompt_snapshots/basic/8/prompt.md),
[two series](tests/prompt_snapshots/chat_ts/90003/prompt.md) and
[trend question](tests/prompt_snapshots/chat_ts/178922/prompt.md).

## Source and license

The dataset card follows the upstream [LICENSE][license] and README text, which specify MIT.
The Hugging Face metadata instead lists Apache-2.0.

[data]: https://huggingface.co/datasets/ChatTSRepo/ChatTS-Training-Dataset/tree/1e2ae56ae0b858d8f7b45ab935ed4346f98df83d
[paper]: https://arxiv.org/abs/2412.03104
[license]: https://huggingface.co/datasets/ChatTSRepo/ChatTS-Training-Dataset/blob/1e2ae56ae0b858d8f7b45ab935ed4346f98df83d/LICENSE
