# Task 2654

A rolling task on the air temperature: the next 16 hours.

`salesforce/gift-oikolab-weather-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: oikolab_weather
```

<!-- signal: temperature, 160578000-162421200 s, 512 values -->
![temperature](signal-1-temperature.svg)

```text
    Channel temperature: Air temperature, unit °C, 0.000277778 Hz, 160578000-162421200 s.
```

```text
Forecast the next 16 values of the hourly air temperature at 2 m above the ground near Monash University in Clayton, Australia.
```

## Target

```text
162421200-162478800 s
```
