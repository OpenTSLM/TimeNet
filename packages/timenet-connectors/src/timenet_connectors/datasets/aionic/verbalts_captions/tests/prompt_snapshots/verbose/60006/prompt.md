# Task 60006

Both synthetic channels are shown so their relationship can be described.

`aionic/verbalts-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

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

```text
Describe the trend, seasonal cycles, high-frequency components and local features of variable 1. The first signal is variable 1. Explain how the second signal, variable 2, relates to it. Use the VerbalTS conventions. An x-axis flip reverses time and a y-axis flip negates values. Forward shifts move samples earlier and backward shifts move them later, with wraparound.
```

## Target

```text
The description of the variable 1:
The time series has a high frequency signal of 32 frequencies.
There is a season of 2.
The time series has a linear and down trend.
There is a single peak at beginning.The middle part has a sag.A single peak at end area.
Flip the variable 1 along x-axis can get variable 2.

```
