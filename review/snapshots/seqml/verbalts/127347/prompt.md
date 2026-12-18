# seqml/verbalts@1.0.0 · Task 127347 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This is the variable of TI_Av.
The main season cycles is around 1 pi.
For the ovearll shape, the time series rise obviously.
At the end: there are 1 peaks, the time series drop obviously.
The distribution of the value in time series is symmetrical, and has low kurtosis.
At the beginning: the time series slowly rise.
At the middle: there are 1 peaks, the time series going up rapidly.
```

## Target

```text
Record 1:
  Source: VerbalTS istanbul_traffic
```

<!-- signal: TI_Av, 18576000-18662400 s, 144 values -->
![TI_Av](signal-1-TI_Av.svg)

```text
    Channel TI_Av: Istanbul traffic index variable (z-scored), 0.00166667 Hz, 18576000-18662400 s.
```
