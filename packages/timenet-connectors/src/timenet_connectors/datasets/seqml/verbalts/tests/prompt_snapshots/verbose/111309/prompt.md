# Task 111309

A single named channel is generated from the released description.

`seqml/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This sequence is MULL.
For the ovearll shape, the time series has no obvious trend direction.
At the end: there are 2 peaks, the values in the time series are slightly climbing.
The distribution of the value in time series is shifted to the positive, and has normal kurtosis.
At the middle: the time series going down rapidly.
At the beginning: the time series going up rapidly.
The main season cycles is around 2 pi.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: MULL, 37854000-37962000 s, 120 values -->
![MULL](signal-1-MULL.svg)

```text
    Channel MULL: ETTm1 variable (z-scored), 0.00111111 Hz, 37854000-37962000 s.
```
