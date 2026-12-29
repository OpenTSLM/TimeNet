# Task 31520

A rolling task on the solar radiation, which is 0 at night.

`salesforce/gift-oikolab-weather-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: oikolab_weather
```

<!-- signal: surface_solar_radiation, 136587600-138430800 s, 512 values -->
![surface_solar_radiation](signal-1-surface_solar_radiation.svg)

```text
    Channel surface_solar_radiation: Surface solar radiation, unit W/m², 0.000277778 Hz, 136587600-138430800 s.
```

```text
Forecast the next 16 values of the hourly solar radiation that reaches a horizontal surface on the ground near Monash University in Clayton, Australia.
```

## Target

```text
138430800-138488400 s
```
