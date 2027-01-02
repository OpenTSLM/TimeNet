# Task 509028

A 5 s window that holds both arrivals: P at 5.00 s and S at 7.67 s of the recording.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 5 s window.
Record 1:
  Source: Seismic station
```

<!-- signal: E, 4.25-9.25 s, 500 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 4.25-9.25 s.
```

<!-- signal: N, 4.25-9.25 s, 500 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 4.25-9.25 s.
```

<!-- signal: Z, 4.25-9.25 s, 500 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 4.25-9.25 s.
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

```text
P
S
```
