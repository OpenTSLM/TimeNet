# Task 103302

The overall Istanbul traffic index covers a full day at 10-minute intervals.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 144 samples per channel every 10 minutes for istanbul_traffic. Return these channels in order: TI. Values are dimensionless z-scores.

This is the variable of TI.
At the beginning: the time series going down rapidly.
The main season cycles is around 1 pi.
At the middle: there are 1 peaks, the time series has a sharp upward trend.
At the end: the time series has a slow downward trend.
For the ovearll shape, the time series has a sharp upward trend.
The distribution of the value in time series is symmetrical, and has low kurtosis.
```

## Target

```text
Record 1:
  Source: VerbalTS istanbul_traffic
```

<!-- signal: TI, 0-86400 s, 144 values -->
![TI](signal-1-TI.svg)

```text
    Channel TI: Istanbul traffic index (z-scored), 0.00166667 Hz, 0-86400 s.
```
