# SLIP pretraining corpus

`leochen085/slip@2.0.0` is a modified subset of the
[SLIP release](https://huggingface.co/datasets/LeoChen085/SlipDataset/tree/e5e4871a9f376ff5377ed16c598e7a84a160664a).
It contains **513,327 records and 1,031,643 signals** from 36 sources. This version contains
records only. Consumers of the mixed caption and classification tasks in 1.0.0 should pin that
version for reproducibility. Use `leochen085/slip-captions` for one captioning task per record.

## Selection

| From the pinned release | Windows |
| --- | ---: |
| Pretraining rows in 17 Parquet files | 618,508 |
| Excluded ChatTS rows | 105,085 |
| Excluded Dalia windows | 96 |
| Retained pretraining records | 513,327 |

The [paper](https://arxiv.org/abs/2603.11950) uses 11 separate downstream collections for
evaluation. Their 74,248 training windows and 18,167 test windows are outside this corpus.
Mixing the training windows into pretraining would expose evaluation signals and labels.
For example, 372 of the 399 PPG test rows have an identical waveform in at least one of the
three PPG training splits. The unused evaluation files are never downloaded.

The ChatTS rows include answers without their questions. Some refer to a particular variable
or begin with a yes or no answer. The same signal array can be paired with many different
questions. Dalia has 96 windows with one channel entirely missing. These windows are excluded
as a whole. No samples are filled in. The file names and SHA-256 digests in
[checksums.sha256](checksums.sha256) pin the exact inputs to these rules. An unexpected file
digest, missing shard, invalid caption or other non-finite value in a retained source fails the build.

## Data contract

- Each record has one source named after the upstream dataset. The `source_record_id` in
  record metadata combines the file stem and zero-based row within that file, for example
  `train-00000-of-00017:0`. Exclusions leave gaps.
- Signals contain the original float32 samples in source order. The axis counts sample
  positions. Some reported rates disagree with the samples, including London Smart Meters.
  Units are unspecified. The names of the seven multichannel layouts were checked against
  channel-specific statistics in the original captions. Single-channel signals carry the
  source name.
- Record annotations `caption0` through `caption3` keep the generated caption and three
  paraphrases verbatim, including duplicates. They may contain grammatical errors, noisy
  feature estimates and contextual claims that cannot be inferred from the samples.
- The other annotations are `source_dataset`, `domain` and, where given, `source_rate` and
  `source_reference` from the authors' metadata table. A dash in that table denotes an
  unspecified value. The original contributing datasets have their own terms.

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
    print(next(read_value(a.value) for a in record.annotations
               if a.key == "caption0"))
```
