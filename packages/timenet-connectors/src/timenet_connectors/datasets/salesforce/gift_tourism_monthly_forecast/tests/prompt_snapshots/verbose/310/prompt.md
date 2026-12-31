# Task 310

The horizon of the competition: the last 24 months of a series.

`salesforce/gift-tourism-monthly-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 282 steps.
Record 1:
  Source: tourism_monthly
```

<!-- signal: tourism_demand, 282 steps, 282 values -->
![tourism_demand](signal-1-tourism_demand.svg)

```text
    Channel tourism_demand: Monthly tourism demand.
```

```text
Forecast the next 24 values of one monthly tourism demand series from the tourism forecasting competition.
```

## Target

```text
steps 282-306
```
