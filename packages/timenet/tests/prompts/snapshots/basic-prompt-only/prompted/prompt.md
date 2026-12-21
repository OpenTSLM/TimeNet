# Task 2

The basic renderer without the options line, on a task whose own prompt lists the options and says how to answer, as TSAQA prompts do.

`BasicPromptRenderer(shuffle_options=False, show_options=False)`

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
What is the subject doing? Choose one of: light, moderate-vigorous, sedentary, sleep. Answer with the label only.
```

## Target

```text
sleep
```
