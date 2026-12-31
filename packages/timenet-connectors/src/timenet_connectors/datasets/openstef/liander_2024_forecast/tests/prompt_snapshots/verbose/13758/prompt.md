# Task 13758

The active power of a substation installation.

`openstef/liander-2024-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 460800 s window.
Record 1:
  Source: power measurements
```

<!-- signal: active_power, 4173300-4634100 s, 512 values -->
![active_power](signal-1-active_power.svg)

```text
    Channel active_power: Active power, unit W, 0.00111111 Hz, 4173300-4634100 s.
```

```text
Forecast the next 16 values of the active power, every 15 minutes, of one installation at a substation in the Netherlands.
```

## Target

```text
4634100-4648500 s
```
