# Task 103302

The overall Istanbul traffic index covers a full day at 10-minute intervals.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 144 samples per channel every 10 minutes for istanbul_traffic. Return these channels in order: TI. Values are dimensionless z-scores.

The series is TI.
At the beginning, the series falls sharply.
The strongest low-frequency component completes one cycle across the window.
In the middle, the series rises sharply and has one peak.
At the end, the series falls slowly.
Overall, the fitted line rises sharply.
The distribution is roughly symmetric with low kurtosis.
```

## Target

```text
Record 1:
  Source: VerbalTS istanbul_traffic
```

<!-- signal: TI, 0-86400 s, 144 values -->
![TI](signal-1-TI.svg)

```text
    Channel TI: Istanbul traffic index (z-scored), 0.00166667 Hz, 0-86400 s.
```
