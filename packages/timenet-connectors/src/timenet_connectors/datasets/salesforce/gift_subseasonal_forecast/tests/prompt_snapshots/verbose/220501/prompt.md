# Task 220501

The 14-day total precipitation of a grid cell.

`salesforce/gift-subseasonal-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 44236800 s window.
Record 1:
  Source: subseasonal
```

<!-- signal: total_precipitation, 656121600-700358400 s, 512 values -->
![total_precipitation](signal-1-total_precipitation.svg)

```text
    Channel total_precipitation: 14-day total precipitation, unit mm, 1.15741e-05 Hz, 656121600-700358400 s.
```

```text
Forecast the next 16 values of the 14-day total precipitation in one grid cell of the contiguous United States, where the value of each day covers the 14 days that start on that day.
```

## Target

```text
700358400-701740800 s
```
