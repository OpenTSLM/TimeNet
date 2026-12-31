# Task 2014

A rolling task: the next 16 months of a series that is rounded to hundreds.

`salesforce/gift-tourism-monthly-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 108 steps.
Record 1:
  Source: tourism_monthly
```

<!-- signal: tourism_demand, 108 steps, 108 values -->
![tourism_demand](signal-1-tourism_demand.svg)

```text
    Channel tourism_demand: Monthly tourism demand.
```

```text
Forecast the next 16 values of one monthly tourism demand series from the tourism forecasting competition.
```

## Target

```text
steps 108-124
```
