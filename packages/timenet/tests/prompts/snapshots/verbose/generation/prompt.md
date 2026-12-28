# Task 2

A generation task without an input. The answer is two Records.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate two recordings of wrist acceleration in g, each 30 s long at 100 Hz. The first rises steadily from 0 g to 3 g, and the second falls steadily from 3 g to 0 g.
```

## Target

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
Record 2:
  Source: Axivity AX3
```

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-2-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```
