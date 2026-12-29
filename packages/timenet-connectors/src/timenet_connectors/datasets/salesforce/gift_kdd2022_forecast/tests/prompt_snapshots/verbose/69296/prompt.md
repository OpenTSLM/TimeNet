# Task 69296

The 48-hour horizon of the competition, at the end of the series.

`salesforce/gift-kdd2022-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 307200 s window.
Record 1:
  Source: kdd2022
```

<!-- signal: active_power, 18873600-19180800 s, 512 values -->
![active_power](signal-1-active_power.svg)

```text
    Channel active_power: Wind turbine active power, unit kW, 0.00166667 Hz, 18873600-19180800 s.
```

```text
Forecast the next 288 values of the active power that one wind turbine generates, in kilowatts, averaged over 10 minutes.
```

## Target

```text
19180800-19353600 s
```
