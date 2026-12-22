# Task 35976

A 500 Hz ECG window with an anomaly label for the whole window.

`time-mqa/tsqa@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 0-0.128 s, 64 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series, 500 Hz, 0-0.128 s.
```

```text
The following data represents ECG (Electrocardiogram) signals, which record the electrical activity of the heart during each heartbeat and serve as an important tool for diagnosing heart diseases. Using a signal sampled at a frequency of 500 Hz, we can determine whether abnormalities are present in the human body. The input Time Serie is <series 1>. Please determine whether there are anomalies in this time series given information above.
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
