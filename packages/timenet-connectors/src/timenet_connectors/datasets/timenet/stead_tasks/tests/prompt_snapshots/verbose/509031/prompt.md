# Task 509031

Both arrivals, asked for on the whole recording.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Seismic station
```

<!-- signal: E, 0-60 s, 6000 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 0-60 s.
```

<!-- signal: N, 0-60 s, 6000 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 0-60 s.
```

<!-- signal: Z, 0-60 s, 6000 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 0-60 s.
```

```text
Locate the P arrival (p_arrival) and the S arrival (s_arrival) of the earthquake.
Answer with the name and the time of each event, one per line, such as "<name> (1-2 s)" or "<name> (at 5 s)". If there are none, answer "No events".
```

## Target

```text
p_arrival (at 5 s)
s_arrival (at 7.67 s)
```
