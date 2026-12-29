# Task 54304

The last week of demand in South Australia, the horizon of the Monash archive.

`salesforce/gift-australian-electricity-demand-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 921600 s window.
Record 1:
  Source: australian_electricity_demand
```

<!-- signal: demand, 413280000-414201600 s, 512 values -->
![demand](signal-1-demand.svg)

```text
    Channel demand: Electricity demand without large industrial users, unit MW, 0.000555556 Hz, 413280000-414201600 s.
```

```text
Forecast the next 336 values of the half-hourly electricity demand of one Australian state, without large industrial users.
```

## Target

```text
414201600-414806400 s
```
