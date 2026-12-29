# Task 442721

The 14-day mean temperature of a grid cell.

`salesforce/gift-subseasonal-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 44236800 s window.
Record 1:
  Source: subseasonal
```

<!-- signal: mean_temperature, 202262400-246499200 s, 512 values -->
![mean_temperature](signal-1-mean_temperature.svg)

```text
    Channel mean_temperature: 14-day mean temperature, unit °C, 1.15741e-05 Hz, 202262400-246499200 s.
```

```text
Forecast the next 16 values of the 14-day average of the daily mean temperature at 2 meters in one grid cell of the contiguous United States, where the value of each day covers the 14 days that start on that day.
```

## Target

```text
246499200-247881600 s
```
