# Task 174002

Anomaly detection, test row 6001: room occupancy data, 33 values that barely change. With row 6000, the family covers a medical and an environmental source.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 33 steps, 33 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: This time series contains experimental data of room occupancy, such as temperature, humidity, light, and CO2. Ground-truth occupancy was obtained from time stamped pictures that were taken every minute.
```

```text
Determine whether the given time series contains anomalies.
Respond ONLY with the letter of the correct choice (T or F).

Choices:
T: True.
F: False.

Options:
  - T: True.
  - F: False.
Answer with one label (T, F).
```

## Target

```text
F
```
