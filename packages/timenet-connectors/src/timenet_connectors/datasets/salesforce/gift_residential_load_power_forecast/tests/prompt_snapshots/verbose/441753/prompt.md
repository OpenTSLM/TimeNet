# Task 441753

The maximum of the power readings in each minute.

`salesforce/gift-residential-load-power-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 30720 s window.
Record 1:
  Source: residential_load_power
```

<!-- signal: load_power_max, 22690260-22720980 s, 512 values -->
![load_power_max](signal-1-load_power_max.svg)

```text
    Channel load_power_max: Maximum load power per minute, unit kW, 0.0166667 Hz, 22690260-22720980 s.
```

```text
Forecast the next 16 values of the highest load power reading in each minute of one household in Adelaide, Australia.
```

## Target

```text
22720980-22721940 s
```
