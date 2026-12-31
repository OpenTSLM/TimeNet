# Task 3023

A rolling task with a short history of 21 months.

`salesforce/gift-tourism-monthly-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 21 steps.
Record 1:
  Source: tourism_monthly
```

<!-- signal: tourism_demand, 21 steps, 21 values -->
![tourism_demand](signal-1-tourism_demand.svg)

```text
    Channel tourism_demand: Monthly tourism demand.
```

```text
Forecast the next 16 values of one monthly tourism demand series from the tourism forecasting competition.
```

## Target

```text
steps 21-37
```
