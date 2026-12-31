# Task 1109

A rolling task: 16 hours after the longest history.

`salesforce/gift-borealis-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: borealis
```

<!-- signal: power, 8978400-10821600 s, 512 values -->
![power](signal-1-power.svg)

```text
    Channel power: Household power, unit kW, 0.000277778 Hz, 8978400-10821600 s.
```

```text
Forecast the next 16 values of the hourly mean electric power that one home in Waterloo, Ontario, draws, in kilowatts.
```

## Target

```text
10821600-10879200 s
```
