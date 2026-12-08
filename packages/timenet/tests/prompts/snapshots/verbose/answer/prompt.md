# Task 2

`VerbosePromptRenderer(render_options=True, render_answer_instructions=True, shuffle_options=False)`

## Input

```text
Record 1:
  Source: Axivity AX3
    Channel x: Wrist acceleration, unit g, 50 Hz, 0-600 s.
```

<!-- signal: x, 0-600 s, 30000 values -->
![x](signal-1-x.svg)

```text
What is the subject doing?
```

## Target

```text
A slow sway, with two short peaks.

Walking.
Stopping twice.
```
