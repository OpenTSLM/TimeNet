# Task 1252

A task with the horizon of BuildingsBench: the last 24 hours. The history has gaps.

`salesforce/gift-borealis-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: borealis
```

<!-- signal: power, 18068400-19911600 s, 512 values -->
![power](signal-1-power.svg)

```text
    Channel power: Household power, unit kW, 0.000277778 Hz, 18068400-19911600 s.
```

```text
Forecast the next 24 values of the hourly mean electric power that one home in Waterloo, Ontario, draws, in kilowatts.
```

## Target

```text
19911600-19998000 s
```
