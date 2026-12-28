# Task 2

A forecasting task that asks for the time of the next event, with an interval as its answer.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  Source: Axivity AX3
```

<!-- signal: x, 0-10 s, 1000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-10 s.
```

```text
When does the next event happen?
```

## Target

```text
10-20 s
```
