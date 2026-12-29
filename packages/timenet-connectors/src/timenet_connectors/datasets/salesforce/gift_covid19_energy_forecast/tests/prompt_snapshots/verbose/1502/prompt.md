# Task 1502

The horizon of the competition: the last 24 hours of the series.

`salesforce/gift-covid19-energy-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: covid19_energy
```

<!-- signal: load, 90010800-91854000 s, 512 values -->
![load](signal-1-load.svg)

```text
    Channel load: City electricity load, unit kW, 0.000277778 Hz, 90010800-91854000 s.
```

```text
Forecast the next 24 values of the hourly total electricity load of a metropolitan area.
```

## Target

```text
91854000-91940400 s
```
