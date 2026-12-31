# Task 247742

A weather variable: the wind speed near the station Dongsi.

`salesforce/gift-beijing-air-quality-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: beijing_air_quality
```

<!-- signal: WSPM, 123840000-125683200 s, 512 values -->
![WSPM](signal-1-WSPM.svg)

```text
    Channel WSPM: Wind speed, unit m/s, 0.000277778 Hz, 123840000-125683200 s.
```

```text
Forecast the next 16 values of the hourly wind speed at the weather station nearest to one air quality monitoring station in Beijing.
```

## Target

```text
125683200-125740800 s
```
