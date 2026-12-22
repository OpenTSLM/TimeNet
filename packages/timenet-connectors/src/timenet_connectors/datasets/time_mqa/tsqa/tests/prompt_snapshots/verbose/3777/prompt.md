# Task 3777

Environmental readings indexed by sample position, with a normal window as the target.

`time-mqa/tsqa@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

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
The following data is derived from an environmental monitoring wireless sensor network system designed to collect environmental data with high spatial and temporal resolution. It has been deployed in mountainous and urban areas. Specifically, it includes environmental parameters such as temperature, humidity, wind speed, and soil moisture. Using this data, it is possible to determine whether abnormal events are present in the environment. The input Time Serie is <series 1>. Please determine whether there are anomalies in this time series given information above.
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
