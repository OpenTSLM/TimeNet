# seqml/verbalts@1.0.0 · Task 33440 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
The description of the variable 1:
There are double peaks at middle.A single peak at end area.
The time series has a high frequency signal of 32 frequencies.
There is 1 season cycle.
The time series has a linear and up trend.
The variable 2 is the flip of variable 1 along y-axis.

```

## Target

```text
Record 1:
  Source: VerbalTS synthetic_m
```

<!-- signal: variable 1, 128 steps, 128 values -->
![variable 1](signal-1.svg)

```text
    Channel variable 1: Synthetic generated variable.
```

<!-- signal: variable 2, 128 steps, 128 values -->
![variable 2](signal-2.svg)

```text
    Channel variable 2: Synthetic generated variable.
```
