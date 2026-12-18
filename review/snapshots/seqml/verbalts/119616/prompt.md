# seqml/verbalts@1.0.0 · Task 119616 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This sequence is MUFL.
At the end: there are 1 peaks, the time series drop obviously.
At the middle: the time series going up rapidly.
At the beginning: there are 1 peaks, the time series going down rapidly.
The distribution of the value in time series is shifted to the negative, and has high kurtosis.
For the ovearll shape, the time series decreases by time.
The main season cycles is around 1 pi.
```

## Target

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: MUFL, 4752000-4860000 s, 120 values -->
![MUFL](signal-1-MUFL.svg)

```text
    Channel MUFL: ETTm1 variable (z-scored), 0.00111111 Hz, 4752000-4860000 s.
```
