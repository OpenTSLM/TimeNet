# Task 92521

The HUFL electricity window starts at zero and contains 120 samples at 15-minute intervals.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 120 samples per channel every 15 minutes for ETTm1. Return these channels in order: HUFL. Values are dimensionless z-scores.

The series is HUFL.
The strongest low-frequency component completes one cycle across the window.
The distribution is negatively skewed with low kurtosis.
At the beginning, the series falls sharply.
Overall, the fitted line rises sharply.
In the middle, the series rises sharply.
At the end, the series falls sharply and has one peak.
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
