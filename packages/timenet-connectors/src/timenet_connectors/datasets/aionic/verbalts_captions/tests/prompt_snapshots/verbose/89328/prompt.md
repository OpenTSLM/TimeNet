# Task 89328

A full day of the Istanbul traffic index is supplied in 10-minute intervals.

`aionic/verbalts-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: VerbalTS istanbul_traffic
```

<!-- signal: TI, 0-86400 s, 144 values -->
![TI](signal-1-TI.svg)

```text
    Channel TI: Istanbul traffic index (z-scored), 0.00166667 Hz, 0-86400 s.
```

```text
Describe the Istanbul traffic index TI, sampled every 10 minutes.
```

## Target

```text
This is the variable of TI.
At the beginning: the time series going down rapidly.
The main season cycles is around 1 pi.
At the middle: there are 1 peaks, the time series has a sharp upward trend.
At the end: the time series has a slow downward trend.
For the ovearll shape, the time series has a sharp upward trend.
The distribution of the value in time series is symmetrical, and has low kurtosis.
```
