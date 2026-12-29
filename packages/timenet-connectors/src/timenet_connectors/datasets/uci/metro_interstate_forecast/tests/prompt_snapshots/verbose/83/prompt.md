# Task 83

The series before the long gap, with missing hours in the history.

`uci/metro-interstate-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: traffic counter
```

<!-- signal: traffic_volume, 5108400-6951600 s, 512 values -->
![traffic_volume](signal-1-traffic_volume.svg)

```text
    Channel traffic_volume: Traffic volume, 0.000277778 Hz, 5108400-6951600 s.
```

```text
Forecast the next 16 values of the number of vehicles per hour on westbound Interstate 94 between Minneapolis and St Paul.
```

## Target

```text
6951600-7009200 s
```
