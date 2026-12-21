# HiTSR

The `november-rain/hitsr` connector builds time-series reasoning tasks from the
[numerical HiTSR release](https://huggingface.co/datasets/November-Rain/HiTSR/tree/566be99bf403051df326eeb883d4e3888cbe508b).
It keeps the published train and test splits. Each input series retains its full length,
source order, and zero-based sample indices.

| HiTSR level | TimeNet task | Train | Test |
| --- | --- | ---: | ---: |
| 1 · Numerical questions | `AnswerTask` | 54,000 | 6,000 |
| 2 · Pattern reasoning | `ClassificationTask` | 45,625 | 5,071 |
| 3 · Scenario reasoning | `ClassificationTask` with a rationale | 3,515 | 401 |
| **Total** | | **103,140** | **11,472** |

## Level 1 · Numerical questions

The connector starts with `prompt_1` and `answer_1`. Four question families need corrections.

- **Multi-series comparisons.** HiTSR compares each series up to the end of the shortest
  series. The question states this limit because longer series can contain a different
  extremum beyond it. All 20,000 source answers omit the requested index. The connector
  adds `c_meta.winner_index` to the answer.
- **Minimum and maximum.** The question requires exact values and first occurrence indices
  in `<max>` and `<min>` tags. The training rows store that answer in `answer_1`.
  All 2,000 test rows store it in `answer_2`. For a constant series, both extrema first
  occur at index 0. The target reports a tie for those 421 rows.
- **Starting and ending values.** On 79 rows, the source answer rounds distinct endpoints
  to the same three-decimal value. The target uses the original endpoint values so the
  reader can see which is higher.
- **Subseries retrieval.** The published answer names the series and the index range
  before listing the values. The question asks for those details and the ordered list.

## Level 2 · Pattern reasoning

The connector combines `prompt_3` with the options and uses the published letter in `truth` as
the target. It removes blank options and options that repeat the keyed description. The
remaining options keep their original letters. The task's label set contains those letters.

Seven training rows have fewer than two distinct usable options. One has four blank options.
Six have four identical descriptions. The connector skips these rows before creating records
or tasks. Each exclusion has a source filename, the original row ID, and a reason in
[excluded_samples.json](excluded_samples.json).

## Level 3 · Scenario reasoning

The target contains the published reasoning followed by the keyed letter on its own line.
The question requests this format. In 3,906 of the 3,916 rows, the source reasoning already
ends with a matching tag such as `<answer>C</answer>`. The connector removes that final tag
from the rationale so the renderer supplies the letter once.

## Tracing a sample

Use the task metadata fields `file` and `id` to find the original row in the pinned release.
When the connector edits a question, answer, or option list, the metadata retains the original
text under its source field name. For example, `answer_1` holds the original comparison answer
and `answer` holds the original tagged scenario rationale.
