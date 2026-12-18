# seqml/verbalts@1.0.0 · Task 116594 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This sequence is OT.
At the middle: the time series has a slow upward trend.
The main season cycles is around 1 pi.
For the ovearll shape, the time series has no obvious trend direction.
The distribution of the value in time series is symmetrical, and has low kurtosis.
At the beginning: the time series has a slow downward trend.
At the end: the time series has no obvious trend direction.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: OT, 29970000-30078000 s, 120 values -->
![OT](signal-1-OT.svg)

```text
    Channel OT: ETTm1 variable (z-scored), 0.00111111 Hz, 29970000-30078000 s.
```
