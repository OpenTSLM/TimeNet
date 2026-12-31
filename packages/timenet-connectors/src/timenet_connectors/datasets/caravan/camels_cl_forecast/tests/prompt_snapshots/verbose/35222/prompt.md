# Task 35222

Missing days in the history of a gauge.

`caravan/camels-cl-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 44236800 s window.
Record 1:
  Source: camelscl
```

<!-- signal: streamflow, 227318400-271555200 s, 512 values -->
![streamflow](signal-1-streamflow.svg)

```text
    Channel streamflow: Daily streamflow, unit mm/d, 1.15741e-05 Hz, 227318400-271555200 s.
```

```text
Forecast the next 16 values of the daily mean discharge of a river at one gauge, divided by the area of its catchment.
```

## Target

```text
271555200-272937600 s
```
