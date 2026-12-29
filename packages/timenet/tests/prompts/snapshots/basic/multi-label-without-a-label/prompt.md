# Task 2

A multi-label task to which no label applies. The instruction and the reply say so with `None`.

`BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

<!-- signal: x, 10-20 s, 1000 values -->
![x](signal-1-x.svg)

```text
axis_note: x points along the forearm
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](signal-2-y.svg)

<!-- signal: z, 10-20 s, 1000 values -->
![z](signal-3-z.svg)

```text
age_band: 38-52
placement: dominant wrist
instructions: Use only the acceleration.
Which label matches the input?
Options:
- light
- moderate-vigorous
- sedentary
- sleep
Answer with every label that applies, one per line. If no option applies, answer "None".
```

## Target

```text
None
```
