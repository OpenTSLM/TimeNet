# time-mqa/tsqa@1.0.0 · Task 140109 · TSEditingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 154 steps, 154 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series with gaps.
```

```text
The Self-regulation of Slow Cortical Potentials dataset, provided by the University of Tuebingen, involves EEG recordings from a healthy subject controlling a cursor on a screen through cortical potentials. The sampling frequency of this dataset is 256 Hz. The input Time Series are <series 1>. Please give full time series with missing value imputed. The missing values are represented by 'X'.
```

## Target

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 154 steps, 154 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```
