# Task 255777

Missing days in the history of a gauge.

`caravan/camels-br-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 44236800 s window.
Record 1:
  Source: camelsbr
```

<!-- signal: streamflow, 1068595200-1112832000 s, 512 values -->
![streamflow](signal-1-streamflow.svg)

```text
    Channel streamflow: Daily streamflow, unit mm/d, 1.15741e-05 Hz, 1068595200-1112832000 s.
```

```text
Forecast the next 16 values of the daily mean discharge of a river at one gauge, divided by the area of its catchment.
```

## Target

```text
1112832000-1114214400 s
```
