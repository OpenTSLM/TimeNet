# Task 60006

The second synthetic channel reverses the first in time.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 128 samples per channel at successive steps for synthetic_m. Return these channels in order: variable 1, variable 2. Values are dimensionless z-scores. In the description, an x-axis flip reverses time and a y-axis flip negates values. Shifts wrap around. Forward moves values to earlier steps and backward to later steps.

The description of the variable 1:
The time series has a high frequency signal of 32 frequencies.
There is a season of 2.
The time series has a linear and down trend.
There is a single peak at beginning.The middle part has a sag.A single peak at end area.
Flip the variable 1 along x-axis can get variable 2.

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
