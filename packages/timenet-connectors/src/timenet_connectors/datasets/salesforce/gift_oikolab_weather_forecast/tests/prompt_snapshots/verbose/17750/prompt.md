# Task 17750

A rolling task on the pressure, whose history has a gap where the source values overflowed.

`salesforce/gift-oikolab-weather-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: oikolab_weather
```

<!-- signal: mean_sea_level_pressure, 4579200-6422400 s, 512 values -->
![mean_sea_level_pressure](signal-1-mean_sea_level_pressure.svg)

```text
    Channel mean_sea_level_pressure: Mean sea level pressure, unit Pa, 0.000277778 Hz, 4579200-6422400 s.
```

```text
Forecast the next 16 values of the hourly mean sea level pressure near Monash University in Clayton, Australia.
```

## Target

```text
6422400-6480000 s
```
