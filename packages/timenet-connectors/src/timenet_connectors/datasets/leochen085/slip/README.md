# SLIP pretraining corpus

`leochen085/slip@2.0.0` is a subset of the pretraining data in the
[SLIP release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a).
It contains **513,279 records and 1,031,595 signals** from 36 sources. It has no tasks.
Version 1.0.0 mixed the pretraining data with the evaluation collections.

## Where did the caption tasks go?

Version 1.0.0 used each distinct caption for a window as an answer. That produced 2,151,848
training tasks. The signals alone do not tell the model which channels or features the caption
generator chose at random. Some paraphrases also change the meaning. For example, a rise between
samples 0 and 159 becomes a rise from 0 to 159 page views.

Version 2.0.0 keeps all four captions on each retained record as annotations. For training, use
`leochen085/slip-captions@1.0.0`. It reuses these signals and asks explicit questions about
statistics and linear trends. It has 460,549 tasks, one per window with at least one such claim.
The other 52,730 windows remain in this corpus.

## Selection

| From the pinned release | Windows |
| --- | ---: |
| Pretraining rows in 17 Parquet files | 618,508 |
| Excluded: ChatTS rows | 105,085 |
| Excluded: windows with a missing channel, all from dalia | 96 |
| Excluded: windows with only zeros | 48 |
| Retained pretraining records | 513,279 |

The [paper](https://arxiv.org/abs/2603.11950) uses 11 separate downstream collections for
evaluation. Their 74,248 training windows and 18,167 test windows are outside this corpus.
Mixing the training windows into pretraining would expose evaluation signals and labels.
For example, 372 of the 399 PPG test rows have an identical waveform in at least one of the
three PPG training splits. The evaluation files are never downloaded.

No samples are filled in. The build logs the number of rows that each rule excludes. It stops if a
number differs from this table, or if a retained window has a missing caption or a sample that is
not finite.

## Data fixes

The dropped rows are still in the
[pinned source files](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a/data).
An example gives the file and the zero-based row in it.

| Fix | Windows | Reason | Example |
| --- | ---: | --- | --- |
| ChatTS rows are dropped | 105,085 | The captions answer questions that the release does not contain. The same signal can have many different answers. | `train-00014-of-00017:4061` |
| Windows with a missing channel are dropped | 96 | All samples of a dalia channel are NaN. | `train-00012-of-00017:34918` has no Y-axis acceleration |
| Windows with only zeros are dropped | 48 | There is no signal to describe, and some captions say “mean is nan”. | `train-00002-of-00017:32679` |
| The reported 65 Hz is not used for the time axis | 22,514 | The median heart rate would be 35 beats per minute in mendeley and 31 in Phyatt. | The `source_rate` annotation keeps the reported rate |

## Known problems that are kept

The windows and captions below are kept as published. Check a claim of a caption before you use it as
a training target.

- **Paraphrase labels:** 378,194 paraphrases across 126,288 windows start with `Paraphrase 1:`,
  `Paraphrase 2:` or `Paraphrase 3:`. For example, all three labels appear in
  `train-00000-of-00017:16068`. These prefixes can teach a model to repeat the labels.
- **Positions described as values:** some paraphrases turn sample positions into measurements.
  In Web Traffic window `train-00006-of-00017:5777`, `caption0` describes an increase between
  samples 0 and 159. The first paraphrase calls this “an initial rise from 0 to 159 views”.
- **Repeated windows:** 4,584 windows repeat an earlier window sample for sample, for example 1,904 in
  ERA5 Pressure, 1,024 in ERA5 Surface, 984 of the 2,964 in mendeley and 351 in ppg_ecg. If you split
  this corpus, keep equal windows in the same split.
- **Noise, cycles and missing trends:** the [upstream code][noise] removes one sine wave with a period
  of 360, 480, 720 or 1,440 samples and calls the rest noise. As a result, 97.4% of the noise labels
  say “high noise”, also for clean ECG signals. It detects cycles with the same wave, also in random
  walks, and says “no trend” for a perfect straight line.
- **dalia activities:** the activity in the caption does not belong to the signals. A classifier
  that separates walking from sitting has a balanced accuracy of 53%, and guessing gives 50%. The same
  classifier reaches 82% on Capture24 windows of the same length and normalization.
- **mendeley emotions:** 1,164 of the 2,964 windows have an identical window with a different
  emotion. For example, `train-00010-of-00017:4900` says “Mixed” and `train-00010-of-00017:6623`
  says “Sad”. Every caption says “high-valence”.
- **ppg_ecg blood pressure:** the [upstream code][bp] checks the categories in the wrong order. A
  pressure of 165/85 becomes “hypertension stage 1” instead of stage 2. The release does not contain
  the measured values, so the affected windows cannot be found.

[noise]: https://github.com/yuc0805/SLIP/blob/3fdfa9b911148a397b4d28a4a20e70a820ed1f3c/data_generator/data_to_attribute.py#L282-L286
[bp]: https://github.com/yuc0805/SLIP/blob/3fdfa9b911148a397b4d28a4a20e70a820ed1f3c/data_generator/caption_generator.py#L610-L619

## Data contract

- Each record has one source named after the upstream dataset. The `source_record_id` in
  record metadata combines the file stem and zero-based row within that file, for example
  `train-00000-of-00017:0`. Exclusions leave gaps.
- Signals contain the original float32 samples in source order. Units are unspecified.
- Capture24 has a time axis at 30 Hz, and dalia, maus and ppg_ecg have one at 65 Hz. Their heart
  rates or walking cadence agree with these rates. All other axes count sample positions, because
  the reported rate can be wrong or cannot be confirmed.
- The channels of the seven multichannel sources have the names that the original captions use,
  and a type such as ECG or accelerometer. The order of the channels was checked against
  channel-specific statistics in the captions. Single-channel signals carry the source name.
- Record annotations `caption0` through `caption3` keep the generated caption and three
  paraphrases verbatim, including duplicates. They may contain grammatical errors, noisy
  feature estimates and contextual claims that cannot be inferred from the samples.
- The other annotations are `source_dataset`, `domain` and, where given, `source_rate` and
  `source_reference` from the authors' metadata table. The `source_rate` is the reported rate, also
  where the signals do not agree with it. The original contributing datasets have their own terms.

## Local build

```bash
uv run timenet-build build leochen085/slip --keep-cache
```

```python
from timenet import TimeNet
from timenet.types import read_value

with TimeNet().open("leochen085/slip@2.0.0") as reader:
    record = next(reader.iter_records())
    print(record.metadata["source_record_id"])
    print(record.signals[0].to_numpy())
    print(next(read_value(a.value) for a in record.annotations if a.key == "caption0"))
```
