# Task 6891

The power of zone 3.

`uci/tetouan-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 307200 s window.
Record 1:
  Source: distribution networks
```

<!-- signal: zone_3_power, 7111800-7419000 s, 512 values -->
![zone_3_power](signal-1-zone_3_power.svg)

```text
    Channel zone_3_power: Power consumption of a distribution network, unit kW, 0.00166667 Hz, 7111800-7419000 s.
```

```text
Forecast the next 16 values of the electric power used by zone 3 of the city of Tetouan in Morocco, every 10 minutes.
```

## Target

```text
7419000-7428600 s
```
