# Task 110216

A turbine at low power that stops at the end of the forecast window.

`salesforce/gift-kdd2022-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 307200 s window.
Record 1:
  Source: kdd2022
```

<!-- signal: active_power, 8367600-8674800 s, 512 values -->
![active_power](signal-1-active_power.svg)

```text
    Channel active_power: Wind turbine active power, unit kW, 0.00166667 Hz, 8367600-8674800 s.
```

```text
Forecast the next 16 values of the active power that one wind turbine generates, in kilowatts, averaged over 10 minutes.
```

## Target

```text
8674800-8684400 s
```
