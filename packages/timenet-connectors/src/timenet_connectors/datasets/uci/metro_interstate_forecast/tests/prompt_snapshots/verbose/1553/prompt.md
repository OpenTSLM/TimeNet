# Task 1553

The series after the long gap.

`uci/metro-interstate-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: traffic counter
```

<!-- signal: traffic_volume, 85629600-87472800 s, 512 values -->
![traffic_volume](signal-1-traffic_volume.svg)

```text
    Channel traffic_volume: Traffic volume, 0.000277778 Hz, 85629600-87472800 s.
```

```text
Forecast the next 16 values of the number of vehicles per hour on westbound Interstate 94 between Minneapolis and St Paul.
```

## Target

```text
87472800-87530400 s
```
