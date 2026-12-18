# time-mqa/tsqa@1.0.0 · Task 75427 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 191 steps, 191 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
This dataset aims to estimate heart rate during physical exercise using wrist-worn PPG sensors and sampled at 125 Hz from subjects aged 18 to 35. The input Time Series are <series 1>. Please predict the next 28 time series point given information above.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 28 steps, 28 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
