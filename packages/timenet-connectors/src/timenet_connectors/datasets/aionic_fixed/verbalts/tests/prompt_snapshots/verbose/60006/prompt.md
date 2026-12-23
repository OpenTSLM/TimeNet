# Task 60006

The second synthetic channel reverses the first in time.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 128 samples per channel at successive steps for synthetic_m. Return these channels in order: variable 1, variable 2. Values are dimensionless z-scores.

The high-frequency component completes 32 cycles across the window.
The seasonal component completes 2 cycles across the window.
Variable 1 has a downward linear trend.
At the beginning, there is a single peak.
In the middle, there is a sag.
At the end, there is a single peak.
Variable 2 is variable 1 in reverse time order.
```

## Target

```text
Record 1:
  Source: VerbalTS synthetic_m
```

<!-- signal: variable 1, 128 steps, 128 values -->
![variable 1](signal-1.svg)

```text
    Channel variable 1: Synthetic variable (z-scored).
```

<!-- signal: variable 2, 128 steps, 128 values -->
![variable 2](signal-2.svg)

```text
    Channel variable 2: Synthetic variable (z-scored).
```
