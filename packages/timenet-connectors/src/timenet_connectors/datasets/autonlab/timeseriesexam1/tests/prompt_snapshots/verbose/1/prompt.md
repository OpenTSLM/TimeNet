# Task 1

Similarity analysis: a yes-or-no question that compares two series.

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
Record 2:
  Source: series
```

<!-- signal: series, 1024 steps, 1024 values -->
![series](signal-2-series.svg)

```text
    Channel series: TimeSeriesExam series.
```

```text
Are the given two time series likely to have the same underlying distribution?
Options:
  - No, they have different underlying distribution
  - Yes, they have the same underlying distribution: Gaussian White Noise
Answer with one label (No, they have different underlying distribution, Yes, they have the same underlying distribution: Gaussian White Noise).
```

## Target

```text
No, they have different underlying distribution
```
