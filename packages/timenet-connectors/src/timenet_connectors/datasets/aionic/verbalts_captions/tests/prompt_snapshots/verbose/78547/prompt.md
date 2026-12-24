# Task 78547

The HUFL signal is supplied at 15-minute intervals and the corrected caption is the answer.

`aionic/verbalts-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: VerbalTS ETTm1
```

<!-- signal: HUFL, 0-108000 s, 120 values -->
![HUFL](signal-1-HUFL.svg)

```text
    Channel HUFL: ETTm1 variable (z-scored), 0.00111111 Hz, 0-108000 s.
```

```text
The electricity series HUFL is sampled every 15 minutes. Describe the distribution and overall trend. Which frequency from 1 to 9 cycles per window is strongest? Describe the trend and any peaks in each third.

Use these definitions:
- Trend: fit a straight line to the window or third. Multiply its slope per sample by the number of samples. Within ±0.1, there is no clear trend. Within ±0.2, the series rises or falls slowly. Within ±0.3, it rises or falls. Beyond ±0.3, it rises or falls sharply.
- Skewness: within ±0.5, the distribution is roughly symmetric. Otherwise, it is positively or negatively skewed.
- Kurtosis: excess kurtosis is low below -0.5, normal within ±0.5 and high above 0.5.
- Peak: count a peak only if it exceeds the 10 samples on each side within that third.
```

## Target

```text
The series is HUFL.
The strongest low-frequency component completes one cycle across the window.
The distribution is negatively skewed with low kurtosis.
At the beginning, the series falls sharply.
Overall, the fitted line rises sharply.
In the middle, the series rises sharply.
At the end, the series falls sharply and has one peak.
```
