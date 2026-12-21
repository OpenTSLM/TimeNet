# Task 181022

Characterization, test row 13021: hourly Uber pickups in one zone, 209 values that are all 0.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 209 steps, 209 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A numerical sequence of hourly aggregated Uber pickup counts (integer values) for a single New York City taxi zone, where each element represents the total number of pickups recorded in that zone during one hour.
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
