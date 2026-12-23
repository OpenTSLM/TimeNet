# Task 28001

The univariate synthetic target uses a step axis with 128 samples.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 128 samples per channel at successive steps for synthetic_u. Return these channels in order: variable 1. Values are dimensionless z-scores.

The seasonal component completes one cycle across the window.
The high-frequency component completes 64 cycles across the window.
Variable 1 has a downward logistic trend.
At the beginning, there are double peaks.
```

## Target

```text
Record 1:
  Source: VerbalTS synthetic_u
```

<!-- signal: variable 1, 128 steps, 128 values -->
![variable 1](signal-1.svg)

```text
    Channel variable 1: Synthetic variable (z-scored).
```
