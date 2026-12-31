# Task 47524

The next 16 half-hours of demand in South Australia.

`salesforce/gift-australian-electricity-demand-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 921600 s window.
Record 1:
  Source: australian_electricity_demand
```

<!-- signal: demand, 206418600-207340200 s, 512 values -->
![demand](signal-1-demand.svg)

```text
    Channel demand: Electricity demand without large industrial users, unit MW, 0.000555556 Hz, 206418600-207340200 s.
```

```text
Forecast the next 16 values of the half-hourly electricity demand of one Australian state, without large industrial users.
```

## Target

```text
207340200-207369000 s
```
