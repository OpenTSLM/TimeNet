# time-mqa/tsqa@1.0.0 · Task 36482 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 8 steps, 8 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
This dataset includes data from Yahoo's servers and various service metrics, allowing us to assess the operational status of the related equipment based on the information provided. The input Time Serie is <series 1>. Please determine whether there are anomalies in this time series given information above.
Label set: anomaly_point
Options:
  - Normal Point: The series includes no anomaly.
  - Anomaly Point: The series includes an anomaly.
Answer with one label (Normal Point, Anomaly Point).
```

## Target

```text
Normal Point
```
