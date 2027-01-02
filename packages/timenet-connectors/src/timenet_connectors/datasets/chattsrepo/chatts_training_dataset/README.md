# ChatTS training dataset

**`chattsrepo/chatts-training-dataset@2.0.0` is for training only.** We selected questions from the
[ChatTS training files][data] described in the [ChatTS paper][paper]. We removed known sources
of error and kept the original samples and answer text. Generated answers can still contain
incorrect calculations, descriptions or speculative explanations. Version 1.0.0 has all rows of the
five source files.

| Source file | Source rows | Training questions kept |
| --- | ---: | ---: |
| `align_256` | 105,035 | 80,917 |
| `align_random` | 105,085 | 81,139 |
| `sft` | 44,802 | 37,661 |
| `ift` | 6,373 | 0 |
| `dev` | 1,000 | 0 |
| Total | 262,295 | 199,717 |

## Data fixes

The `data_fixes` field of the dataset card lists these fixes. The dropped rows are still in the
[original files][data].

All 1,000 development rows also appear in `align_random`. Their training copies remain eligible.
Do not use the upstream development set to evaluate a model trained on this edition.
All 6,373 instruction-following prompts in `ift` state twice the actual sample count.

We applied the following rules in order to the other three files. Line numbers start at one.
The build logs the number of rows that each rule excludes.

1. We dropped 32,052 rows where a whole number in the question or in the answer is twice the
   length of a series. For example, `align_256` line 4 says “The length of the time series is
   512” about 256 samples, and `sft` line 54 says “over the 512 data points”.
2. We dropped 16,804 alignment rows that ask for mean values “for every 16 points” and get
   them for another interval. For example, the answer of `align_256` line 9 lists 32 means of
   8 points each.
3. We dropped all 5,002 supervised fine-tuning (`sft`) comparisons with a “modified version”.
   For example, line 1,468 says a spike was lost. Both arrays contain it around index 263.
4. Among the remaining rows, we dropped 496 rows where identical questions on identical
   ordered signals have different answers, including paraphrases. We kept the first occurrence
   of each remaining question and dropped 283 exact repeats.
5. We dropped 441 single-series answers that give the minimum as the maximum or vice versa.
   The stated number must be within 0.005 of the opposite extreme and farther than 0.005
   from the correct one. For example, `sft` line 5,462 interprets the maximum of 3.06 as a
   sharp drop. The filter checks explicit phrases. It can miss indirect references or
   answers about multiple series.
6. We dropped 127 answers with a range ending beyond the longest series, including
   `align_random` line 49,610, which describes a change between points 709 and 795 in a
   759-sample series. An endpoint equal to the sample count can be an exclusive bound.

A malformed sample, empty answer or mismatch between the prompt and the number or lengths of
its series stops the build.

## Known remaining errors

Before applying rules 5 and 6, we compared 119 random questions with their samples. A central statement
about the signal was wrong in 5 of 68 alignment answers and in 7 of 51 `sft` answers. A minor
flaw, such as a number that is assigned to the wrong quantity, was found in 15 and 12 more.

- A language model wrote the `sft` answers, and some calculations are wrong. For example,
  `sft` line 1 says that −8.51 is below −10.
- Of 254 `sft` answers to “What is the value at point N”, 79 do not give the value at that
  index. In 51 of them, the value is that of a neighboring point.
- 2,340 alignment answers contain Chinese characters in an English sentence.
- 24,876 questions say “output their numbers”. In 14,419 of them, the series have names only,
  and the answers use the names.

## How to read an example

Questions share 25,423 recordings with 57,218 synthetic series. The horizontal axis counts
samples. There is no common sampling rate or physical unit. Each task records the source folder
in `source_config` and the line in its `train.jsonl` file in `source_line`. Each recording stores
a SHA-256 digest of the ordered channel lengths and float64 samples.

The stored question uses `[s01]`, `[s02]` and so on in place of the original `<ts><ts/>`
markers. The basic renderer lists the named signals separately. To place each signal where
its marker appeared, use the connector renderer.

```python
from timenet import TimeNet
from timenet.prompts import render
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset import ChatTSPromptRenderer

with TimeNet().open("chattsrepo/chatts-training-dataset@2.0.0") as reader:
    task = next(reader.iter_tasks())
    prompt = render(task, ChatTSPromptRenderer())
```

See the rendered [single series](tests/prompt_snapshots/basic/7/prompt.md),
two series with the [basic renderer](tests/prompt_snapshots/basic/81456/prompt.md) and the
[connector renderer](tests/prompt_snapshots/chat_ts/81456/prompt.md), and a
[trend question](tests/prompt_snapshots/chat_ts/162071/prompt.md).

## Source and license

The dataset card follows the upstream [LICENSE][license] and README text, which specify MIT.
The Hugging Face metadata instead lists Apache-2.0.

[data]: https://huggingface.co/datasets/ChatTSRepo/ChatTS-Training-Dataset/tree/1e2ae56ae0b858d8f7b45ab935ed4346f98df83d
[paper]: https://arxiv.org/abs/2412.03104
[license]: https://huggingface.co/datasets/ChatTSRepo/ChatTS-Training-Dataset/blob/1e2ae56ae0b858d8f7b45ab935ed4346f98df83d/LICENSE
