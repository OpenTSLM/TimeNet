# Task 664

The power of zone 1.

`uci/tetouan-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 307200 s window.
Record 1:
  Source: distribution networks
```

<!-- signal: zone_1_power, 6469200-6776400 s, 512 values -->
![zone_1_power](signal-1-zone_1_power.svg)

```text
    Channel zone_1_power: Power consumption of a distribution network, unit kW, 0.00166667 Hz, 6469200-6776400 s.
```

```text
Forecast the next 16 values of the electric power used by zone 1 of the city of Tetouan in Morocco, every 10 minutes.
```

## Target

```text
6776400-6786000 s
```
