# OpenSQA

`bash-lab/opensqa@2.0.0` contains 426,392 training questions and generated answers from the
[OpenSQA release](https://huggingface.co/datasets/BASH-Lab/OpenSQA/tree/ed16a14854a531ba9e71a6786e92a8f427b06b95)
used in [LLaSA](https://arxiv.org/abs/2406.14498). The source versions v1 and v2 ask different
questions about the same recordings. Both use the records from
[`bash-lab/sensorcaps@1.0.0`](../sensorcaps/README.md). Caption tasks remain in SensorCaps.

**PAMAP2 warning.** The source questions and answers assume two complete sets of XYZ readings.
The third column called gyroscope Z in the source is magnetometer X. The other five labels
also refer to the wrong axes or sensors. The inherited channel names follow the
[original PAMAP2 recordings](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring).
The generated text retains the original assumptions and can make incorrect claims about the
measurements. Filter out tasks with `task.metadata["corpus"] == "pamap2"` for uses that depend
on reliable axis names in the text.

## What the model receives

Each answer task has one record with six signals, a question in `task.prompt` and a single
answer in `task.targets[0]`. Record annotations, including the activity and sensor location, are
excluded from the task inputs. The question itself can name the activity. The generator saw
additional text and derived features. Some answers may depend on that context or contain factual
errors. These are training examples with generated supervision. No evaluation split is supplied.

| Corpus | Records | v1 questions | v2 questions |
| --- | ---: | ---: | ---: |
| HHAR | 9,166 | 87,635 | 44,680 |
| MotionSense | 4,534 | 43,591 | 22,000 |
| PAMAP2 | 9,672 | — | 47,070 |
| Shoaib | 10,500 | 100,054 | 51,112 |
| UCI | 2,088 | 20,100 | 10,150 |

All 35,960 parent records are inherited. Retained questions reference 35,926 of them.
To trace a task, use `corpus` and `source_version` in its metadata to find the file in
[release.json](release.json). The source line is `source_row + 1`. The one-based `qa_index`
counts pairs in the original response, including earlier pairs that were excluded.

## How the conversion is checked

Each file is checked against its SHA-256 digest before any exclusions are applied. All 62,248
rows are matched by corpus and row number. The two arrays in each row must match the six
SensorCaps channels sample for sample at float32 precision. A missing window, an unexpected
question layout or a change in the number of tasks stops the build.

The source stores several questions and answers in one message. Numbered headings separate
the pairs, including instructions that end with a period. List markers and heading formatting
are removed. The following exclusions apply to this release.

- The 239 rows listed under `excluded` have ambiguous boundaries, inconsistent numbering or
  incomplete pairs. The lists in the manifest use one-based line numbers.
- On 984 rows listed under `truncated`, only the unfinished final block is dropped.
- Seven targets give a hint instead of an answer. Another 8,707 questions match the
  [text filter](parser.py) for references to captions, narrations, summaries or other withheld
  context. The filter uses explicit phrases and cannot identify every implicit reference.

## Signals and timing

Each channel has 60 float32 samples. Relative times are reconstructed using
`round(linspace(0, 119, 60)) / 20` seconds, spanning 0 to 5.95 seconds. The offsets reflect
subsampling in the [generator](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation_pamap2.py).
Physical units are unspecified across corpora.

The six PAMAP2 channels in order are `accelerometer_16g_y`, `accelerometer_16g_z`,
`accelerometer_6g_x`, `gyroscope_y`, `gyroscope_z` and `magnetometer_x`. In 3,231 windows the
original recordings had missing measurements. The published arrays are consistent with
upstream zero filling before resampling. No missingness mask is available. See the
[SensorCaps notes](../sensorcaps/README.md) for the signal comparison and timing assumptions.

## Rendered test examples

Each snapshot shows the complete prompt, six plots and the generated answer.

- [HHAR with numbered question and answer headings](tests/prompt_snapshots/verbose/2282/prompt.md)
- [HHAR with a final instruction that has no question mark](tests/prompt_snapshots/verbose/6159/prompt.md)
- [PAMAP2 with the gyroscope and magnetometer discrepancy](tests/prompt_snapshots/verbose/197922/prompt.md)
