# Task 174001

Anomaly detection, test row 6000: an ECG, 170 values.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 170 steps, 170 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: This is an electrocardiogram (ECG) time series, and the anomalies represent ventricular premature contractions. The ECG recordings were made using Del Mar Avionics model 445 two-channel reel-to-reel Holter recorders, and the analog signals were recreated for digitization using a Del Mar Avionics model 660 playback unit. The digitization rate (360 samples per second per channel) was chosen to accommodate the use of simple digital notch filters to remove 60 Hz (mains frequency) interference.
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
T
```
