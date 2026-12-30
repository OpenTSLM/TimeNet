# Task 2

A scalar task with a prompt. Only the verbose renderer adds the quantity and the unit.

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
Predict peak_acceleration (g).
What is the highest acceleration in this recording?
```

## Target

```text
2.999
```
