# SensorCaps activity classification

`timenet/sensorcaps-activity@1.0.0` asks which activity a person is performing during
a six-second window. Each task contains the three accelerometer and three gyroscope
signals from [SensorCaps](../../bash_lab/sensorcaps/README.md). Each signal has 60
readings. The activity comes from the source summary. The model sees the question,
signals and eight possible labels. The summary, feature arrays and generated captions
remain on the inherited records and are excluded from the task inputs.

| Activity | Training windows |
| --- | ---: |
| Walking | 5,196 |
| Sitting | 4,842 |
| Standing | 4,394 |
| Climbing stairs | 3,593 |
| Descending stairs | 3,204 |
| Biking | 2,698 |
| Jogging | 1,926 |
| Lying | 401 |

The 26,254 windows come from HHAR, MotionSense, Shoaib and UCI. The 9,672 PAMAP2
records have different physical channels, so they are outside this task. All windows
belong to the training split. The release lacks subject identifiers. A random split
could put windows from the same participant in both training and evaluation. Some
activities are limited to specific source datasets. For example, only UCI has lying
windows, so a model could exploit differences between sensors or placements.

## Data fixes

The connector keeps the first copy of each window with identical float32 readings
across all six channels. All 34 duplicate pairs have the same activity. They are
sitting windows from MotionSense. For example, lines 829 and 1,163 in the
[original file][source] match exactly. Both remain in the parent corpus. A conflict
between the activities of duplicate windows stops conversion.

[source]: https://huggingface.co/datasets/BASH-Lab/SensorCaps/blob/4242e07feaacb0ee3aff86182a62914fa7abacef/data/motion_v2-00000-of-00001.jsonl

## Build and inspect

```sh
uv run timenet-build build timenet/sensorcaps-activity --auto-build
```

Rendered training prompts show [standing](tests/prompt_snapshots/verbose/1/prompt.md),
[jogging](tests/prompt_snapshots/verbose/9569/prompt.md) and
[lying](tests/prompt_snapshots/verbose/24175/prompt.md).
