# Task 235427

Representative earthquake trace, `109C.TA_20060723155859_EV`, magnitude 3.6 at 102 km. The P wave arrives at 7.00 s, the S wave at 18.94 s, and the coda ends at 28.96 s.

`smousavi05/stead@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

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
Does this seismogram show a local earthquake or only noise?
Label set: trace_category
Options:
  - earthquake: The trace holds the P wave and the S wave of a local earthquake.
  - noise: The trace holds no known earthquake.
Answer with one label (earthquake, noise).
```

## Target

```text
earthquake
```
