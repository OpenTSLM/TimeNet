# Task 1

The basic renderer on a classification task without its own prompt: the default question, with the options on one line.

`BasicPromptRenderer(shuffle_options=False)`

## Input

<!-- signal: x, 10-20 s, 1000 values -->
![x](<test_renderer_snapshot[basic-classification][signal-1-x].svg>)

```text
axis_note: x points along the forearm
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](<test_renderer_snapshot[basic-classification][signal-2-y].svg>)

<!-- signal: z, 10-20 s, 1000 values -->
![z](<test_renderer_snapshot[basic-classification][signal-3-z].svg>)

```text
age_band: 38-52
placement: dominant wrist
instructions: Use only the acceleration.
Which label matches the input? Options: light, moderate-vigorous, sedentary, sleep. Answer with one label.
```

## Target

```text
sleep
```
