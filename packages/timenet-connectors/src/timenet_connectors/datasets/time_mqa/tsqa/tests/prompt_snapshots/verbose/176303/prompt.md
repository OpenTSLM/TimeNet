# Task 176303

Two missing samples in a 24-step series. The answer describes how to estimate them.

`time-mqa/tsqa@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 24 steps, 24 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series with gaps.
```

```text
Given the data points <series 1>, how would you impute the missing values?
```

## Target

```text
The missing values could be estimated using linear interpolation or by applying a seasonal decomposition approach if the missing values fall within an identifiable cycle. Here, using linear interpolation would seem appropriate due to the sequential nature in the series.
```
