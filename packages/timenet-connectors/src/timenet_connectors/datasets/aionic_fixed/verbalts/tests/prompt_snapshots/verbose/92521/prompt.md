# Task 92521

The HUFL electricity window starts at zero and contains 120 samples at 15-minute intervals.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 120 samples per channel every 15 minutes for ETTm1. Return these channels in order: HUFL. Values are dimensionless z-scores.

This sequence is HUFL.
The main season cycles is around 1 pi.
The distribution of the value in time series is shifted to the negative, and has low kurtosis.
At the beginning: the time series going down rapidly.
For the ovearll shape, the time series going up rapidly.
At the middle: the time series has a sharp upward trend.
At the end: there are 1 peaks, the time series going down rapidly.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: HUFL, 0-108000 s, 120 values -->
![HUFL](signal-1-HUFL.svg)

```text
    Channel HUFL: ETTm1 variable (z-scored), 0.00111111 Hz, 0-108000 s.
```
