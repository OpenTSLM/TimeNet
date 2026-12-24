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
The Istanbul traffic index TI is sampled every 10 minutes. Describe the distribution and overall trend. Which frequency from 1 to 9 cycles per window is strongest? Describe the trend and any peaks in each third.

Use these definitions:
- Trend: fit a straight line to the window or third. Multiply its slope per sample by the number of samples. Within ±0.1, there is no clear trend. Within ±0.2, the series rises or falls slowly. Within ±0.3, it rises or falls. Beyond ±0.3, it rises or falls sharply.
- Skewness: within ±0.5, the distribution is roughly symmetric. Otherwise, it is positively or negatively skewed.
- Kurtosis: excess kurtosis is low below -0.5, normal within ±0.5 and high above 0.5.
- Peak: count a peak only if it exceeds the 10 samples on each side within that third.
```

## Target

```text
The series is TI.
At the beginning, the series falls sharply.
The strongest low-frequency component completes one cycle across the window.
In the middle, the series rises sharply and has one peak.
At the end, the series falls slowly.
Overall, the fitted line rises sharply.
The distribution is roughly symmetric with low kurtosis.
```
