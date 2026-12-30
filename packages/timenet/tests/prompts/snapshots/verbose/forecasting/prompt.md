# Task 2

A forecasting task with a Signal as its answer, which starts where the input ends.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Axivity AX3
```

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Forecast the next 30 s.
```

## Target

<!-- signal: x, 30-60 s, 3000 values -->
![x](signal-2-x.svg)

```text
Channel x: Wrist acceleration, unit g, 100 Hz, 30-60 s.
```
