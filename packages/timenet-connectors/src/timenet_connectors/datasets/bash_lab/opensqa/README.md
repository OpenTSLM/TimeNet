# OpenSQA

> [!WARNING]
> **Withdrawn from the TimeNet registries. Avoid using these questions and answers for
> training or evaluation.** The connector remains available for local inspection and
> reproduction. The filters below leave factual errors and unsupported claims in the
> generated answers.

For example, MotionSense v2, line 3,405, question 1 calls 10.707235 a peak on accelerometer Z.
It is the first Y reading. Z peaks at 3.459919. HHAR v2, line 2,529, question 5 infers social
interaction and attentiveness from small movements while sitting. Both examples come from
the [original training files][training].

In 211,629 of the 322,113 retained questions, the question includes the SensorCaps activity
label as whole words. A model can often give a plausible answer from the question alone.

A numerical check isolated 2,298 pairs that named one sensor family and one axis. Each
answer gave one distinct number with at least four decimal places that matched a reading
on exactly one channel within 0.0000501. In 600 pairs the number fell outside the named
axis's range. This check flags suspect examples. The subset is too selective to estimate
the overall error rate.

[training]: https://huggingface.co/datasets/BASH-Lab/OpenSQA/tree/ed16a14854a531ba9e71a6786e92a8f427b06b95/data

## Source and conversion

`bash-lab/opensqa@2.0.2` contains 322,113 training questions and generated answers from the
[OpenSQA release](https://huggingface.co/datasets/BASH-Lab/OpenSQA/tree/ed16a14854a531ba9e71a6786e92a8f427b06b95)
used in [LLaSA](https://arxiv.org/abs/2406.14498). The source versions v1 and v2 ask different
questions about the same recordings. Both use the records from
[`bash-lab/sensorcaps@1.0.1`](../sensorcaps/README.md). Caption tasks remain in SensorCaps.

**PAMAP2 is excluded.** The source questions and answers assume two complete sets of XYZ
readings. For example, the third column called gyroscope Z is magnetometer X in the
[original PAMAP2 recordings](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring).
The corrected SensorCaps labels cannot fix the generated text. No PAMAP2 question file is
requested and no PAMAP2 record is imported into this dataset.

## What the model receives

Each answer task has one record with six signals, a question in `task.prompt` and a single
answer in `task.targets[0]`. Record annotations, including the activity and sensor location, are
excluded from the task inputs. The question itself can name the activity. The generator saw
additional text and derived features. Some answers may depend on that context or contain factual
errors. These are training examples with generated supervision. Only the training files are used.
The upstream release also has two `test_*_wild` files and four `tune_*` files.
They are outside this connector's training split.

| Corpus | Records | v1 questions | v2 questions |
| --- | ---: | ---: | ---: |
| HHAR | 9,166 | 86,697 | 25,674 |
| MotionSense | 4,534 | 43,105 | 12,621 |
| Shoaib | 10,500 | 98,747 | 29,744 |
| UCI | 2,088 | 19,907 | 5,618 |

The retained questions reference 26,286 of the 26,288 inherited records.
To trace a task, use `corpus` and `source_version` in its metadata to find the file in
[release.json](release.json). The source line is `source_row + 1`. The one-based `qa_index`
counts pairs in the original response, including earlier pairs that were excluded.

## How the conversion is checked

Each file is checked against its SHA-256 digest before any exclusions are applied. All 52,576
rows are matched by corpus and row number. The two arrays in each row must match the six
SensorCaps channels sample for sample at float32 precision. A missing window, an unexpected
question layout or a change in the number of tasks stops the build.

The source stores several questions and answers in one message. Numbered headings separate
the pairs, including instructions that end with a period. List markers and heading formatting
are removed.

## Data fixes

The dropped text is still in the
[original files](https://huggingface.co/datasets/BASH-Lab/OpenSQA/tree/ed16a14854a531ba9e71a6786e92a8f427b06b95/data).
An example gives the name of the file in [release.json](release.json) and the one-based line in it.

| Fix | Affected | Example |
| --- | ---: | --- |
| PAMAP2 is left out | 9,672 rows | Every row of `pamap2_v2` |
| Rows with incomplete or inseparable questions are dropped | 206 of 52,576 rows | `motion_v1`, line 358 |
| The unfinished last question is dropped | 984 rows | `hhar_v1`, line 65 |
| Pairs that cite withheld context are dropped | 12,487 pairs | `motion_v1`, line 9, question 3 |
| Pairs that mention v2 features computed across axes are dropped | 52,304 pairs | `shoaib_v2`, line 226, question 4 |
| Questions with a hint in place of an answer are dropped | 7 questions | `shoaib_v1`, line 8525, question 8 |

- **PAMAP2:** the questions name the wrong sensor channels, as the introduction describes.
- **Incomplete or inseparable questions:** the boundaries are ambiguous, the numbering is
  inconsistent or an answer is missing. In the example, questions 9 and 10 have no answers. The rows
  are listed under `excluded` in `release.json`.
- **Unfinished last question:** the generated text stops in the middle of a sentence. The other
  questions of the row are kept. The rows are listed under `truncated` in `release.json`.
- **Withheld context:** the generator saw a narration, a caption and derived features that the model
  does not receive. The question in the example asks about “the narration's mention of heavier steps”.
  The [text filter](parser.py) checks questions and answers for explicit references. It can miss
  indirect references.
- **Features computed across axes:** the [v2 generator][features] computes the Fourier transform,
  variance, minimum, maximum and median across X, Y and Z at each time step. The generated text
  treats these as features of individual axes over time. In the Shoaib example, the claimed DC
  component is the sum of the three axes of the first reading. Both questions and answers are
  screened for these features. This can exclude correct answers too. The v1 generator did not
  supply these values.

[features]: https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation.py#L57-L68

## Signals and timing

Each channel has 60 float32 samples. Relative times are reconstructed using
`round(linspace(0, 119, 60)) / 20` seconds, spanning 0 to 5.95 seconds. The offsets reflect
subsampling in the [generator](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation.py).
Physical units are unspecified across corpora.

## Rendered test examples

Each snapshot shows the complete prompt, six plots and the generated answer.

- [HHAR with numbered question and answer headings](tests/prompt_snapshots/verbose/2265/prompt.md)
- [HHAR with a final instruction that has no question mark](tests/prompt_snapshots/verbose/6105/prompt.md)
