# time-mqa/tsqa@1.0.0 · Task 151056 · TSEditingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 256 steps, 256 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series with gaps.
```

```text
This dataset contains arterial blood pressure measurements from 52 pigs, with three vital signs monitored before and after an induced injury. The input Time Series are <series 1>. Please give full time series with missing value imputed. The missing values are represented by 'X'.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 256 steps, 256 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
