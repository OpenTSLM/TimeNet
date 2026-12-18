# time-mqa/tsqa@1.0.0 · Task 33329 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 16 steps, 16 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
This data originates from monitoring systems and devices, and it is used to evaluate system performance or detect anomalies in time series. It also assesses the health and operational performance of devices or services. The dataset includes IOPS metrics recorded during the operation of storage systems or servers. Using this data, we can determine whether anomalies have occurred within the system. The input Time Serie is <series 1>. Please determine whether there are anomalies in this time series given information above.
Label set: anomaly_point
Options:
  - Normal Point: The series includes no anomaly.
  - Anomaly Point: The series includes an anomaly.
Answer with one label (Normal Point, Anomaly Point).
```

## Target

```text
Anomaly Point
```
