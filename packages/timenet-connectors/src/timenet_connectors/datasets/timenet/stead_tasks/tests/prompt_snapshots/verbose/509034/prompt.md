# Task 509034

The depth, 12.73 km. The prompt gives the distance.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  distance: 18.03 km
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
Predict depth (km).
The given distance is measured along the surface, from the station to the epicenter. How deep was the earthquake, in km?
```

## Target

```text
depth: 12.73 km
```
