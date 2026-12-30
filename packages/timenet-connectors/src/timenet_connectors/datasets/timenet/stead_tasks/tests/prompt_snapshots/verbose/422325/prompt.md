# Task 422325

A 14 s window of `109C.TA_20060723155859_EV` that holds both arrivals: P at 7.00 s and S at 18.94 s of the recording.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 14 s window.
Record 1:
  Source: Seismic station
```

<!-- signal: E, 5.64-19.64 s, 1400 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 5.64-19.64 s.
```

<!-- signal: N, 5.64-19.64 s, 1400 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 5.64-19.64 s.
```

<!-- signal: Z, 5.64-19.64 s, 1400 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 5.64-19.64 s.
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
