# Task 23375

The horizon of the Monash archive: the last 48 stored hours of the pressure.

`salesforce/gift-oikolab-weather-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: oikolab_weather
```

<!-- signal: mean_sea_level_pressure, 358016400-359859600 s, 512 values -->
![mean_sea_level_pressure](signal-1-mean_sea_level_pressure.svg)

```text
    Channel mean_sea_level_pressure: Mean sea level pressure, unit Pa, 0.000277778 Hz, 358016400-359859600 s.
```

```text
Forecast the next 48 values of the hourly mean sea level pressure near Monash University in Clayton, Australia.
```

## Target

```text
359859600-360032400 s
```
