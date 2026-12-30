# Task 1

A 9 s window of a noise recording, `109C.TA_201510210555_NO`. No wave arrives, so the reply is empty.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 9 s window.
Record 1:
  Source: Seismic station
```

<!-- signal: E, 3.07-12.07 s, 900 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 3.07-12.07 s.
```

<!-- signal: N, 3.07-12.07 s, 900 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 3.07-12.07 s.
```

<!-- signal: Z, 3.07-12.07 s, 900 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 3.07-12.07 s.
```

```text
Which seismic waves of an earthquake arrive in this window?
Label set: arriving_waves
Options:
  - P: The P wave arrives in this window.
  - S: The S wave arrives in this window.
Answer with every label that applies (P, S), one per line.
```

## Target
