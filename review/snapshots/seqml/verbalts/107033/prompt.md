# seqml/verbalts@1.0.0 · Task 107033 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This sequence is HULL.
The distribution of the value in time series is shifted to the negative, and has normal kurtosis.
The main season cycles is around 1 pi.
For the ovearll shape, the time series has a sharp downward trend.
At the beginning: there are 1 peaks, the time series has a sharp upward trend.
At the end: the time series decreases by time.
At the middle: there are 1 peaks, the time series has a sharp downward trend.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: HULL, 22788000-22896000 s, 120 values -->
![HULL](signal-1-HULL.svg)

```text
    Channel HULL: ETTm1 variable (z-scored), 0.00111111 Hz, 22788000-22896000 s.
```
