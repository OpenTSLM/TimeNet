# Task 28001

The univariate synthetic target uses a step axis with 128 samples.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 128 samples per channel at successive steps for synthetic_u. Return these channels in order: variable 1. Values are dimensionless z-scores.

The season cycle is 1.
The high frequency component in the time series has the period equal to 64.
The time series has a log and down trend.
The beginning part has double peaks.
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
