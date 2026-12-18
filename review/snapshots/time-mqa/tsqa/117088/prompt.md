# time-mqa/tsqa@1.0.0 · Task 117088 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 102 steps, 102 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
This dataset includes daily time series capturing temperatures measured at weather stations across Australia. The sampling frequency is one day. The input Time Series are <series 1>. Please predict the next 14 time series point given information above.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 14 steps, 14 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
