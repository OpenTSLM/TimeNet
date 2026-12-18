# time-mqa/tsqa@1.0.0 · Task 108375 · TSEditingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 180 steps, 180 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series with gaps.
```

```text
This dataset, sourced from the Kaggle web traffic forecasting competition, contains daily time series data representing the number of hits for 145,063 Wikipedia pages from July 1, 2015, to September 10, 2017. The input Time Series are <series 1>. Please give full time series with missing value imputed. The missing values are represented by 'X'.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 180 steps, 180 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
