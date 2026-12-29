# Task 201017

The minimum of the power readings in each minute.

`salesforce/gift-residential-load-power-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 30720 s window.
Record 1:
  Source: residential_load_power
```

<!-- signal: load_power_min, 15135120-15165840 s, 512 values -->
![load_power_min](signal-1-load_power_min.svg)

```text
    Channel load_power_min: Minimum load power per minute, unit kW, 0.0166667 Hz, 15135120-15165840 s.
```

```text
Forecast the next 16 values of the lowest load power reading in each minute of one household in Adelaide, Australia.
```

## Target

```text
15165840-15166800 s
```
