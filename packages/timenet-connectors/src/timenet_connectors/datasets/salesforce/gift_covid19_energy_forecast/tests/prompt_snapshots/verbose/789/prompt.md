# Task 789

A typical rolling task: the next 16 hours after a history of 512 hours.

`salesforce/gift-covid19-energy-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: covid19_energy
```

<!-- signal: load, 46465200-48308400 s, 512 values -->
![load](signal-1-load.svg)

```text
    Channel load: City electricity load, unit kW, 0.000277778 Hz, 46465200-48308400 s.
```

```text
Forecast the next 16 values of the hourly total electricity load of a metropolitan area.
```

## Target

```text
48308400-48366000 s
```
