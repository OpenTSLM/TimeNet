# time-mqa/tsqa@1.0.0 · Task 154053 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 95 steps, 95 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
This dataset, sourced from the Kaggle web traffic forecasting competition, contains daily time series data representing the number of hits for 145,063 Wikipedia pages from July 1, 2015, to September 10, 2017. The input Time Series are <series 1>. Please predict the next 10 time series point given information above.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 10 steps, 10 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
