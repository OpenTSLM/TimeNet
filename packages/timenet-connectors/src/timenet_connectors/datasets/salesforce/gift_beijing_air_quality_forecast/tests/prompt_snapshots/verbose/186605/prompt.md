# Task 186605

A pollutant: the concentration of PM2.5 at the station Huairou.

`salesforce/gift-beijing-air-quality-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: beijing_air_quality
```

<!-- signal: PM2.5, 57744000-59587200 s, 512 values -->
![PM2.5](signal-1-PM2.5.svg)

```text
    Channel PM2.5: PM2.5 concentration, unit µg/m³, 0.000277778 Hz, 57744000-59587200 s.
```

```text
Forecast the next 16 values of the hourly PM2.5 concentration at one air quality monitoring station in Beijing.
```

## Target

```text
59587200-59644800 s
```
