# time-mqa/tsqa@1.0.0 · Task 138611 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 114 steps, 114 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
The dataset involves EEG recordings from an ALS patient performing self-regulation of slow cortical potentials (SCPs) to control a cursor. The sampling frequency of this dataset is 256 Hz. The input Time Series are <series 1>. Please predict the next 27 time series point given information above.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 27 steps, 27 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
