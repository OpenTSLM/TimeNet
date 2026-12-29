# Task 164

A 16-hour forecast eight hours after a gap of 61 hours, which the history shows as missing.

`salesforce/gift-sceaux-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: sceaux
```

<!-- signal: global_active_power, 8510400-10353600 s, 512 values -->
![global_active_power](signal-1-global_active_power.svg)

```text
    Channel global_active_power: Household active power, unit kW, 0.000277778 Hz, 8510400-10353600 s.
```

```text
Forecast the next 16 values of the hourly mean active power that one house near Paris draws, in kilowatts.
```

## Target

```text
10353600-10411200 s
```
