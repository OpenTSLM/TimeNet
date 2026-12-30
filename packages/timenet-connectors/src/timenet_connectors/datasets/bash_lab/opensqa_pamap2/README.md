# OpenSQA PAMAP2

**Known sensor label errors.** This opt-in dataset keeps the PAMAP2 questions that are
excluded from [OpenSQA](../opensqa/README.md). Use it to study the original generated
supervision. Questions and answers can contradict the measurements.

The [source generator](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation_pamap2.py)
describes the readings as accelerometer and gyroscope XYZ triplets. The
[original PAMAP2 recordings](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring)
show that the columns are shifted. [SensorCaps](../sensorcaps/README.md) supplies the
physical channel names. The question and answer text keeps the original assumptions.

| Source label | Physical channel |
| --- | --- |
| Accelerometer X | Accelerometer ±16 g, Y |
| Accelerometer Y | Accelerometer ±16 g, Z |
| Accelerometer Z | Accelerometer ±6 g, X |
| Gyroscope X | Gyroscope Y |
| Gyroscope Y | Gyroscope Z |
| Gyroscope Z | Magnetometer X |

In [this rendered example](tests/prompt_snapshots/verbose/11/prompt.md), the question
attributes values near −14.7 to gyroscope Z. The magnetometer X plot shows those values.

Of 9,672 windows, 3,231 correspond to original recordings with missing readings. The published
values are consistent with upstream zero filling before resampling. No missingness mask is
available. No further signal repair is performed.

## Opt in

Build the release with `uv run timenet-build build bash-lab/opensqa-pamap2`. Once installed,
load it explicitly with the SDK.

```python
from timenet import TimeNet

pamap2 = TimeNet().load("bash-lab/opensqa-pamap2@1.0.1")
```

This dataset and `bash-lab/opensqa@2.0.1` inherit disjoint sets of records from
`bash-lab/sensorcaps@1.0.0`. Use both datasets to include all five corpora. Task IDs are
local to each release.

The same [OpenSQA conversion checks](../opensqa/README.md#how-the-conversion-is-checked)
apply to the [pinned v2 source](https://huggingface.co/datasets/BASH-Lab/OpenSQA/blob/ed16a14854a531ba9e71a6786e92a8f427b06b95/data/train_pamap2_v2-00000-of-00001.jsonl).

## Data fixes

The dropped text is still in the
[original file](https://huggingface.co/datasets/BASH-Lab/OpenSQA/blob/ed16a14854a531ba9e71a6786e92a8f427b06b95/data/train_pamap2_v2-00000-of-00001.jsonl).
Line numbers start at one.

| Fix | Affected | Reason | Example |
| --- | ---: | --- | --- |
| Rows with inseparable questions are dropped | 33 of 9,672 rows | The boundaries are ambiguous. In the example, the fifth answer is a list with several lines. | Line 29 |
| Pairs that cite withheld context are dropped | 1,773 pairs | The generator saw text that the model does not receive. The example asks about “the temporal narration provided”. | Line 11, question 5 |
| Pairs that mention features computed across axes are dropped | 17,707 pairs | The v2 generator calculated these across X, Y and Z at each time step. | Line 1, question 4 |

The remaining 28,715 training tasks reference 9,572 of the 9,672 records.
