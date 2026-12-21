# TemporalBench

TemporalBench tests how well a model understands and forecasts real time series. The connector
imports the labeled file of the
[Hugging Face release](https://huggingface.co/datasets/Melady/TemporalBench/tree/933abb30da02117480c78bf70e9a30d6c05ab93e),
`task_merged_dev_with_labels_tiers.jsonl`, which the authors call the primary benchmark set. It does
not import the unlabeled evaluation set (the `*_no_labels*` files), the MIMIC-IV subset, which the
authors publish separately on PhysioNet, or M5.

The release is gated on Hugging Face: accept its terms and set `HF_TOKEN` before a build.

## Windows and Records

The file has 144 windows: 50 from PSML (hourly electric load and weather), 50 from Causal Chambers
(a wind tunnel, one sample per second) and 44 from FreshRetailNet-50K (store sales, 16 steps a day).
Each window becomes three Records:

| Record (`metadata["role"]`) | Signals |
| --- | --- |
| `history` | The main series and its covariates over the history. |
| `future_covariates` | The covariates over the forecast horizon. |
| `future` | The main series over the horizon: the forecasting target. |

The main series is `load_power` for PSML, `pressure_downwind` for Causal Chambers and
`sales_censored` for FreshRetailNet. A Causal Chambers window has a fourth Record,
`history_median_filter`. It holds `pressure_downwind_median_filter`, which only the T3 prompts show.

- PSML Signals are hourly, and the Records of a window share one timeline. The published times have
  no time zone, so the Records have no absolute start time.
- Causal Chambers Signals are sampled once a second, and the Records of a window share one timeline.
  Each value sits at its published timestamp, counted from 1970-01-01, the zero of the experiment
  clock. The horizon starts some seconds after the history ends, as published.
- FreshRetailNet Signals are ordinal, so each Record counts its steps from zero, and the history and
  the horizon share no timeline. The source has no dates, and each day skips 22:00 to 06:00.

The history keeps the authors' `meta`, such as PSML's `time_start` and `time_end`, as
`metadata["source_meta"]`, without the file paths on the authors' machines. The future covariates
keep the structured event as `metadata["source_event"]`.

### Missing values

The release marks a missing step as NaN in PSML and as null in the other sources. Both become nulls.

- PSML: four windows (CAISO zones 1 and 2) have no value for any channel but
  `time_position_in_day` from 2018-12-31 01:00 to 23:00.
- Causal Chambers: runs of one or two one-second samples are null, in the history and in the ground
  truth.
- FreshRetailNet: about 23% of the `sales_censored` history is null. The authors' field meanings
  say "NaN means stock-out (demand unobserved)". The ground truth has no nulls.

### Units

Units come only from the authors' field meanings in the prompts. A field meaning that names a unit
gives that unit. One that calls the value unitless, normalized, a multiplier, an index or a flag
makes it dimensionless. All other channels have no unit, which means unknown. Two field meanings do
not match the values: Causal Chambers `current_in` is "motor current (A)" but ranges from about 290
to 500, and `hatch_state` is a "binary control flag" but ranges from 0 to about 45. The connector
keeps the authors' units.

## Tasks

The authors ask all questions of a row in one prompt. Here each question is one
`ClassificationTask` with an ordered label set, and each T2 and T4 row also gives one
`ForecastingTask` whose target is the `future` Record. All tasks belong to the test split.

| Tier | Inputs | Tasks per window (PSML / Causal Chambers / FreshRetailNet) |
| --- | --- | --- |
| T1: the history | `history` | 4 / 3 / 4 questions |
| T2: a forecast without context | `history`, `future_covariates` | 3 questions and 1 forecast |
| T3: the history in its domain context | `history` (and `history_median_filter`) | 5 / 5 / 4 questions |
| T4: a forecast under an event | `history`, `future_covariates` | 3 questions and 1 forecast |

That is 2,066 questions and 288 forecasts. A task's metadata names its `tier`, `source_dataset`,
`sample_id`, `kind` (`mcq` or `forecast`), the authors' row id `source_row_id` and task name
`source_task`, and the authors' `question_key`. A T3 question also keeps `question_name`, and
`family`, `task_code` and `capabilities` where the authors give them. To get the multiple-choice
benchmark alone, select the `ClassificationTask`s.

The prompt of a T2, T3 or T4 question is the authors' question. A T1 prompt asks its four questions
under one task section, so each T1 question gets that section, rewritten for one question, followed
by the property that it asks about, such as `Trend`. The rewrite asks "the multiple-choice
question" instead of "FOUR multiple-choice questions" (Causal Chambers: "the following
multiple-choice questions"), drops the output format, which a renderer gives, and drops "following"
from FreshRetailNet's "Based on the following arrays", because a renderer shows the data before the
question. For example:

```text
Task:
- Based on the arrays (length=480), answer the multiple-choice question about
  the main series.
- Do not use any external knowledge.

Trend
```

Where a prompt shows only some history channels (PSML T1 and T3, Causal Chambers T1), the task's
`scope` names them.

### Context

Each task selects in `input_annotations` the context that its prompt gives:

| Annotation | Owner | Tiers |
| --- | --- | --- |
| `background` | dataset | T3, and PSML and FreshRetailNet T4 |
| `definitions` | dataset | PSML T3 |
| `event` | `future_covariates` | PSML and FreshRetailNet T4 |
| `forecasting_context` | `future_covariates` | Causal Chambers T4 |
| `description` (a field meaning) | each Signal | PSML and FreshRetailNet T4, and Causal Chambers and FreshRetailNet T3 |
| `description` "The main series." | the main series' `history` Signal | all |
| `description` "The history." | `history` and `history_median_filter` | all |
| `description` "The future covariates for the next _n_ steps." | `future_covariates` | T2 and T4 |

Each text is the authors' section without its header line. The prompts call the series that T2 and
T4 forecast "the main series", and the `description` "The main series." shows a model which Signal
that is. The `description` of each input Record tells a model which Record is the history and which
holds the future covariates, in the authors' words; FreshRetailNet Signals have no time, so nothing
else says that the future covariates follow the history. An owner holds each text once. T3 and T4
word some field meanings differently, so a Signal can have two field meanings. Two field meanings
name no stored series, and the connector drops them: FreshRetailNet's `stock_flag`, which is null in
every window, and Causal Chambers' `timestamps`, which are the Signals' time offsets.

Apart from the T1 task section, the connector leaves out the instructions of the prompts (task,
output format and constraints), because they ask for all answers of a row as one JSON object. Each
task keeps its whole prompt, with each data block replaced by `<input data>`, as its `source_prompt`
annotation.

## Checks

The build fails on a source that differs from what the connector expects:

- T2 and T4 of a window hold the same series and ground truth.
- Each data block of each prompt equals the stored series. So the T1 prompts show the T2 history.
  PSML T3 prompts round six channels to three decimals; the check allows that rounding.
- Each prompt has exactly the sections of the layout of its source and tier, so an added blank
  line or paragraph cannot cut a context section short. Every field meaning names a stored series
  or one of the two dropped fields. A data block repeats no key.
- Each T1 task section is the published one for its source and history length.
- PSML `time_start` and `time_end` are a whole number of hours apart and span the history and the
  horizon. Causal Chambers timestamps are whole seconds, one second apart, and the horizon starts
  after the history ends.
- The Causal Chambers median-filtered target has no missing value.

The release keeps the values of each upstream source as the authors processed them. The authors'
label evidence (the statistics behind each label) is not kept, because it holds NaN values that task
metadata cannot store.

## Sources

The windows come from
[FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K),
[PSML](https://zenodo.org/records/5663995) and
[Causal Chambers](https://github.com/juangamella/causal-chamber). Cite TemporalBench
([arXiv:2602.13272](https://arxiv.org/abs/2602.13272)) and the source that you use.
