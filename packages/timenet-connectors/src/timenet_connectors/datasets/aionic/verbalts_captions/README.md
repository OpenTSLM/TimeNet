# VerbalTS Captions

`aionic/verbalts-captions@1.0.0` asks a model to describe one or two time series.
Each `AnswerTask` takes the signal window that the [corrected generation dataset](../../seqml/verbalts/README.md)
uses as its target. The corrected generation caption is the answer.

## Test examples

Each task ID opens a complete Markdown snapshot with the signals, question and expected answer.

| Component | Train | Validation | Test | Example |
| --- | ---: | ---: | ---: | --- |
| Synthetic univariate | 24,000 | 4,000 | 4,000 | [28001](tests/prompt_snapshots/verbose/28001/prompt.md) |
| Synthetic multivariate | 24,000 | 4,000 | 4,000 | [60006](tests/prompt_snapshots/verbose/60006/prompt.md) |
| ETTm1 electricity | 12,936 | 1,610 | 1,610 | [78547](tests/prompt_snapshots/verbose/78547/prompt.md) |
| Istanbul traffic | 8,163 | 1,008 | 1,008 | [89328](tests/prompt_snapshots/verbose/89328/prompt.md) |
| **Total** | **69,099** | **10,618** | **10,618** | |

## What the model sees

The 90,335 tasks keep their parent splits. The model receives the signals and a captioning
instruction. The record's annotations and original text stay out of the model input. The
two-channel prompt asks for the relationship without suggesting a transformation.

The answers for electricity and traffic use fixed categories, such as "falls slowly" or "low
kurtosis". The prompt defines each category, so a model does not have to guess the limits. The
definitions reproduce every trend, skewness, kurtosis and peak label in the 26,335 windows. The
trend value is the slope of the fitted line per sample times the number of samples. Skewness and
kurtosis are the sample estimates that pandas calculates with `skew()` and `kurt()`.

The [VerbalTS authors](https://proceedings.mlr.press/v267/gu25a.html) generated the synthetic
captions from signal parameters and the electricity and traffic captions from measured features.
Weather uses forecasts that can disagree with the observations. BlindWays descriptions can mention
surroundings outside the motion recording. Both components are excluded.

The parent stores a generation instruction in the first paragraph of its prompt. The text after
the first blank line is used unchanged as the answer. The parent
[corrects the templates](../../seqml/verbalts/README.md#templated-captions) once for
both tasks. Frequencies are expressed as cycles per window, and transformations refer to the
stored signal values. Each record retains the source text in `metadata["original_caption"]`.
Several descriptions can fit the same signal, so exact string matching can penalize a valid
caption.

## Local build

```bash
uv run timenet-build build aionic/verbalts-captions --auto-build --keep-cache
```

TimeNet prepares `seqml/verbalts@2.0.0` if needed. The child imports the selected records
and refers to the parent's stored signal values. Keep the parent available when reading the child.
The parent and child share windows, so use the same split boundaries when training on both.
