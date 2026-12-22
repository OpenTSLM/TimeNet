# Task 541

Representative noise trace, `113A.AE_20180115001730_NO`. Nothing in the prompt but the signals may tell noise from an earthquake, so the channel code is not shown.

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
noise
```
