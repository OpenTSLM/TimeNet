# Task 49623

A task with the horizon of BuildingsBench: the last 24 hours of the series.

`salesforce/gift-bdg-2-bear-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: bdg-2_bear
```

<!-- signal: electricity, 61228800-63072000 s, 512 values -->
![electricity](signal-1-electricity.svg)

```text
    Channel electricity: Electricity use, unit kWh, 0.000277778 Hz, 61228800-63072000 s.
```

```text
Forecast the next 24 values of the hourly electricity use of one building on a university campus in Berkeley, California.
```

## Target

```text
63072000-63158400 s
```
