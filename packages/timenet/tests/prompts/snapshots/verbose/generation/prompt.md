# Task 2

A generation task without an input. The answer is a Signal and two Records.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate a rising ramp, a falling ramp and a sine.
```

## Target

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-1-x.svg)

```text
Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Record 1:
  Source: Axivity AX3
```

<!-- signal: y, 0-30 s, 3000 values -->
![y](signal-2-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Record 2:
  Source: Axivity AX3
```

<!-- signal: z, 0-30 s, 3000 values -->
![z](signal-3-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```
