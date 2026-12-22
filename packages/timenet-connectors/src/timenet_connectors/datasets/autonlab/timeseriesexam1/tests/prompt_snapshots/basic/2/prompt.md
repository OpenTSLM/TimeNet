# Task 2

The same question with the basic renderer, which lists the options after the question.

`autonlab/timeseriesexam1@1.0.1` · `BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

<!-- signal: series, 1024 steps, 1024 values -->
![series](signal-1-series.svg)

```text
The given time series has sine wave pattern. How does its amplitude change from the beginning to the end?
Options:
- Increase
- Remain the same
- Decrease
Answer with one label.
```

## Target

```text
Decrease
```
