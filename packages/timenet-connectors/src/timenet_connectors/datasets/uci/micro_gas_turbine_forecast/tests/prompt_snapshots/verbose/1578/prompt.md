# Task 1578

The part of an experiment after a gap.

`uci/micro-gas-turbine-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 512 steps.
Record 1:
  Source: micro gas turbine
```

<!-- signal: electrical_power, 512 steps, 512 values -->
![electrical_power](signal-1-electrical_power.svg)

```text
    Channel electrical_power: Electrical output power, unit W.
```

```text
Forecast the next 16 values of the electrical output power of a micro gas turbine, sampled about once per second.
```

## Target

```text
steps 1237-1253
```
