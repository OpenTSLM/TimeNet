# Task 1002

A typical 16-hour forecast from 512 hours of history.

`salesforce/gift-sceaux-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: sceaux
```

<!-- signal: global_active_power, 59918400-61761600 s, 512 values -->
![global_active_power](signal-1-global_active_power.svg)

```text
    Channel global_active_power: Household active power, unit kW, 0.000277778 Hz, 59918400-61761600 s.
```

```text
Forecast the next 16 values of the hourly mean active power that one house near Paris draws, in kilowatts.
```

## Target

```text
61761600-61819200 s
```
