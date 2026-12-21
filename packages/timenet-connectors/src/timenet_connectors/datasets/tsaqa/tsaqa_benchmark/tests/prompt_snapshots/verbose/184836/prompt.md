# Task 184836

Characterization, test row 16835: daily sales of one Walmart product, 68 values that are all 0. Both characterization rows have a constant source series.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 68 steps, 68 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
```

```text
Is the time series globally stationary?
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
