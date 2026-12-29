# Task 8465

The active power in a medium-voltage cable.

`openstef/liander-2024-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 460800 s window.
Record 1:
  Source: power measurements
```

<!-- signal: active_power, 470700-931500 s, 512 values -->
![active_power](signal-1-active_power.svg)

```text
    Channel active_power: Active power, unit W, 0.00111111 Hz, 470700-931500 s.
```

```text
Forecast the next 16 values of the active power, every 15 minutes, in one medium-voltage cable from a substation in the Netherlands.
```

## Target

```text
931500-945900 s
```
