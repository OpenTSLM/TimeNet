# Task 1061

16 steps after the longest history.

`uci/steel-energy-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 460800 s window.
Record 1:
  Source: electricity meter
```

<!-- signal: electricity_usage, 15776100-16236900 s, 512 values -->
![electricity_usage](signal-1-electricity_usage.svg)

```text
    Channel electricity_usage: Electricity use per 15 minutes, unit kWh, 0.00111111 Hz, 15776100-16236900 s.
```

```text
Forecast the next 16 values of the electricity that a steel company in South Korea uses in each 15 minutes.
```

## Target

```text
16236900-16251300 s
```
