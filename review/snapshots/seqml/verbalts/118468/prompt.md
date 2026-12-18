# seqml/verbalts@1.0.0 · Task 118468 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This sequence is LUFL.
The main season cycles is around 1 pi.
The distribution of the value in time series is symmetrical, and has low kurtosis.
At the beginning: the time series rise obviously.
For the ovearll shape, the time series has no obvious trend direction.
At the middle: the time series going upward.
At the end: there are 1 peaks, the time series going up rapidly.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: LUFL, 5211000-5319000 s, 120 values -->
![LUFL](signal-1-LUFL.svg)

```text
    Channel LUFL: ETTm1 variable (z-scored), 0.00111111 Hz, 5211000-5319000 s.
```
