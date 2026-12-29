# Task 25090

The last 24 hours of a series, the horizon of the BuildingsBench benchmark.

`salesforce/gift-ideal-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: ideal
```

<!-- signal: mains_apparent_power, 36777600-38620800 s, 512 values -->
![mains_apparent_power](signal-1-mains_apparent_power.svg)

```text
    Channel mains_apparent_power: Mains apparent power (hourly mean), unit kW, 0.000277778 Hz, 36777600-38620800 s.
```

```text
Forecast the next 24 values of the hourly mean apparent power, in kilowatts, that one home in or near Edinburgh draws from the mains.
```

## Target

```text
38620800-38707200 s
```
