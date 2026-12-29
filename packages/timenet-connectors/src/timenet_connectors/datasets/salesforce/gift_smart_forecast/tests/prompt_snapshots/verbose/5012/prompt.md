# Task 5012

HomeF shortly after the meter dropout of 2 November 2015, with missing values in the history.

`salesforce/gift-smart-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: smart
```

<!-- signal: electricity_use, 56134800-57978000 s, 512 values -->
![electricity_use](signal-1-electricity_use.svg)

```text
    Channel electricity_use: Electricity use of a home, unit kW, 0.000277778 Hz, 56134800-57978000 s.
```

```text
Forecast the next 16 values of the hourly average electric power use that a meter recorded in one home.
```

## Target

```text
57978000-58035600 s
```
