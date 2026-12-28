# Task 2

A generation task without an input. The answer is two Records.

`BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

```text
Generate two recordings of wrist acceleration in g, each 30 s long at 100 Hz. The first rises steadily from 0 g to 3 g, and the second falls steadily from 3 g to 0 g.
```

## Target

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-1-x.svg)

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-2-x.svg)
