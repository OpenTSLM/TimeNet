# Task 235428

Localization of the P arrival and the S arrival in the same earthquake trace.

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
Locate the P arrival and the S arrival of the earthquake.
Answer with the name and the time of each event, one per line, such as "<name> (1-2 s)" or "<name> (at 5 s)". If there are none, answer "No events".
```

## Target

```text
p_arrival (at 7 s)
s_arrival (at 18.94 s)
```
