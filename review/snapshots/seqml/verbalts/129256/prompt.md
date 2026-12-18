# seqml/verbalts@1.0.0 · Task 129256 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
This is the variable of TI_An.
At the middle: there are 1 peaks, the time series going up rapidly.
At the end: there are 2 peaks, the time series going up rapidly.
The distribution of the value in time series is symmetrical, and has low kurtosis.
At the beginning: the time series going down rapidly.
The main season cycles is around 1 pi.
For the ovearll shape, the time series has a sharp upward trend.
```

## Target

```text
Record 1:
  Source: VerbalTS istanbul_traffic
```

<!-- signal: TI_An, 1900800-1987200 s, 144 values -->
![TI_An](signal-1-TI_An.svg)

```text
    Channel TI_An: Istanbul traffic index variable (z-scored), 0.00166667 Hz, 1900800-1987200 s.
```
