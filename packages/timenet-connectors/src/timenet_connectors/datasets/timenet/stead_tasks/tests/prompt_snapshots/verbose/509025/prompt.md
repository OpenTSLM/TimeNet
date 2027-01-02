# Task 509025

Earthquake or noise, asked on the seconds 3 to 57 of the recording.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 54 s window.
Record 1:
  Source: Seismic station
```

<!-- signal: E, 3-57 s, 5400 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 3-57 s.
```

<!-- signal: N, 3-57 s, 5400 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 3-57 s.
```

<!-- signal: Z, 3-57 s, 5400 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 3-57 s.
```

```text
Does this seismogram show a local earthquake or only noise?
Label set: recording_category
Options:
  - earthquake: The recording shows a local earthquake.
  - noise: The recording shows no known earthquake.
Answer with one label (earthquake, noise).
```

## Target

```text
earthquake
```
