# SensorCaps

`bash-lab/sensorcaps@2.0.0` contains 35,960 wearable sensor windows from HHAR, MotionSense,
PAMAP2, Shoaib and UCI. Each row of the [pinned SensorCaps release][source] becomes one record.
This version preserves the original generated text as annotations and has no training tasks.
The source partitions identify the contributing datasets. They are all training data.

[source]: https://huggingface.co/datasets/BASH-Lab/SensorCaps/tree/4242e07feaacb0ee3aff86182a62914fa7abacef/data

## Data fixes

- **9,672 PAMAP2 windows.** The source labels the sixth channel as gyroscope Z. It is
  magnetometer X. The table below lists all six physical channel names in source order.
  The original values and the text that used the incorrect names are preserved. For example,
  see the first row of the PAMAP2 file in the [original release][source].
- **35,960 caption tasks removed.** Version 1.0.0 used each generated caption as a target.
  The [generator][features] computes the FFT, minimum, maximum, median and variance across
  axes at each reading. The instructions describe them as properties of individual axes
  over time. For example, the first MotionSense caption discusses high gyroscope variance
  while descending stairs. Its source variance array has 120 entries, one per original time
  step. Such statements cannot be trusted as verified targets. The original captions are
  available in `source_caption` and in the assistant messages in the [source files][source].

[features]: https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation.py#L57-L68

## Record annotations

| Keys | Content |
| --- | --- |
| `source_dataset`, `source_partition`, `source_file`, `source_row` | Provenance, with zero-based row numbers |
| `activity_summary`, `sensor_location` | Activity and, for PAMAP2, sensor placement |
| `source_instruction`, `source_caption` | Original system and assistant messages |
| `gyroscope_*`, `accelerometer_*` | Original feature text under the source sensor names |

The feature keys end in `moving_average`, `fft`, `minimum`, `maximum`, `median` or `variance`.
The original NumPy text includes line breaks, complex numbers and ellipses. It describes the
120-reading window before subsampling. The writer loads one row at a time from the JSONL
files and stores the feature values in separate payload files.

## Signals

Each signal contains 60 float32 values. HHAR, MotionSense, Shoaib, and UCI records contain
`accelerometer_x`, `accelerometer_y`, `accelerometer_z`, `gyroscope_x`, `gyroscope_y`, and
`gyroscope_z`, in that order.

PAMAP2 records contain the following physical channels, in order:

| Signal name | Spec type |
| --- | --- |
| `accelerometer_16g_y` | `accelerometer` |
| `accelerometer_16g_z` | `accelerometer` |
| `accelerometer_6g_x` | `accelerometer` |
| `gyroscope_y` | `gyroscope` |
| `gyroscope_z` | `gyroscope` |
| `magnetometer_x` | `magnetometer` |

`16g` and `6g` identify the accelerometers' full-scale ranges, not the stored value units. PAMAP2
records contain this mixed set of channels rather than complete accelerometer and gyroscope XYZ
triplets. Physical identities follow [PAMAP2's column definitions](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring)
and matching against the original recordings.

To read a window and its label from a record, use

```python
import numpy as np
from timenet.types import read_value

values = np.column_stack([signal.to_numpy() for signal in record.signals])
label = next(
    read_value(a.value) for a in record.annotations
    if a.key == "activity_summary"
)
```

Values retain the HF dataset's channel order and undergo only float32 conversion with normal binary
rounding. Units are unspecified because the dataset does not establish consistent physical units
across sources.

## Timing

Signals use an irregular time axis with reconstructed relative offsets:
`round(linspace(0, 119, 60)) / 20` seconds, spanning 0 to 5.95 seconds. This models selection of 60
readings from a 120-reading window at 20 Hz and is applied to all five source partitions, including
PAMAP2. The offsets are reconstructed rather than measured acquisition timestamps or a perfectly
regular 10 Hz cadence.

Dataset annotations record the assumed source rate, window length, reconstruction formula, and
the HF dataset's declared 10 Hz rate. The selection logic is described in the
[general generator](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation.py)
and [PAMAP2 generator](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/llasa_v2_data_generation_pamap2.py).

## Data limitations

PAMAP2's captioning instructions, feature headings, and captions describe the channels as
accelerometer XYZ and gyroscope XYZ. Those descriptions do not match the physical channels listed
above. Captions may therefore contain incorrect claims about particular axes or sensor types.

Original PAMAP2 recordings contain missing measurements marked as NaN. Of the 9,672 PAMAP2 examples,
3,231 correspond to windows with missing values in the included source channels. These gaps are
not exposed in the HF arrays, whose values are consistent with zero filling before resampling.
Resampling spreads the effect of inserted zeros across each window, so finite values do
not imply complete measurements and individual zeros cannot be treated as missing readings.
Neither a missingness mask nor a per-record missingness flag is available through this connector.

The connector retains all HF examples, sensor values, feature text, and captions for benchmark
comparability, subject to float32 rounding. It performs no zero filling, resampling, interpolation,
or substitution of original recordings. Using original signals or a different missing-data policy
would change the inputs behind the features and captions and constitute a different benchmark input.

These captioning inputs also differ from LLaSA's sensor-encoder training tensors. The
[training preparation notebook](https://github.com/BASHLab/LLaSA/blob/bf4d00df0395a61d01945455fb53e41b77933a40/OpenSQA-Parsing-per-Dataset.ipynb)
loads separate sensor arrays and divides acceleration by 9.8. Reproducing those tensors requires
the separate source data and training preprocessing.
