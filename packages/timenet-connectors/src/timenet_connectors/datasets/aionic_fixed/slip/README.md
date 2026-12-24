# SLIP pretraining corpus — Aionic curated edition

`aionic-fixed/slip@1.0.0` is a modified subset of the
[SLIP release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a).
It contains **513,279 records and 1,031,595 signals** from 36 sources. It has no tasks. Use
`aionic-fixed/slip-captions` for training questions about these signals.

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

The ChatTS rows include answers without their questions. Some refer to a particular variable
or begin with a yes or no answer. The same signal array can be paired with many different
questions. No samples are filled in. The build logs the number of rows that each rule excludes.
It stops if a number differs from this table, or if a retained window has a missing caption or a
sample that is not finite.

4,584 windows repeat an earlier window sample for sample, for example 1,904 in ERA5 Pressure, 1,024
in ERA5 Surface, 984 of the 2,964 in mendeley and 351 in ppg_ecg. They are kept. If you split this
corpus, keep equal windows in the same split.

## Data contract

- Each record has one source named after the upstream dataset. The `source_record_id` in
  record metadata combines the file stem and zero-based row within that file, for example
  `train-00000-of-00017:0`. Exclusions leave gaps.
- Signals contain the original float32 samples in source order. Units are unspecified.
- Capture24 has a time axis at 30 Hz, and dalia, maus and ppg_ecg have one at 65 Hz. Their heart
  rates or walking cadence agree with these rates. All other axes count sample positions, because
  the reported rate can be wrong or cannot be confirmed. At the reported 65 Hz, the median heart
  rate would be 35 beats per minute in mendeley and 31 in Phyatt.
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
uv run timenet-build build aionic-fixed/slip --keep-cache
```

```python
from timenet import TimeNet
from timenet.types import read_value

with TimeNet().open("aionic-fixed/slip@1.0.0") as reader:
    record = next(reader.iter_records())
    print(record.metadata["source_record_id"])
    print(record.signals[0].to_numpy())
    print(next(read_value(a.value) for a in record.annotations if a.key == "caption0"))
```
