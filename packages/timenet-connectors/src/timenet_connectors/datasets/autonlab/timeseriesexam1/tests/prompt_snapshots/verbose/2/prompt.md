# Task 2

Pattern recognition: a multiple-choice question about one series, how the amplitude of a sine wave changes. The verbose renderer shows every field of the task.

`autonlab/timeseriesexam1@1.0.1` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: series
```

<!-- signal: series, 1024 steps, 1024 values -->
![series](signal-1-series.svg)

```text
    Channel series: TimeSeriesExam series.
```

```text
The given time series has sine wave pattern. How does its amplitude change from the beginning to the end?
Options:
  - Increase
  - Remain the same
  - Decrease
Answer with one label (Increase, Remain the same, ...).
```

## Target

```text
Decrease
```
