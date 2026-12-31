# Task 396419

The sum of the power readings in each minute.

`salesforce/gift-residential-load-power-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 30720 s window.
Record 1:
  Source: residential_load_power
```

<!-- signal: load_power_sum, 32836200-32866920 s, 512 values -->
![load_power_sum](signal-1-load_power_sum.svg)

```text
    Channel load_power_sum: Sum of load power readings per minute, unit kW, 0.0166667 Hz, 32836200-32866920 s.
```

```text
Forecast the next 16 values of the load power of one household in Adelaide, Australia, given as the sum of the power readings (usually six) in each minute.
```

## Target

```text
32866920-32867880 s
```
