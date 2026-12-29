# Task 1977

The 24-hour horizon of BuildingsBench, at the end of the series.

`salesforce/gift-sceaux-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: sceaux
```

<!-- signal: global_active_power, 121273200-123116400 s, 512 values -->
![global_active_power](signal-1-global_active_power.svg)

```text
    Channel global_active_power: Household active power, unit kW, 0.000277778 Hz, 121273200-123116400 s.
```

```text
Forecast the next 24 values of the hourly mean active power that one house near Paris draws, in kilowatts.
```

## Target

```text
123116400-123202800 s
```
