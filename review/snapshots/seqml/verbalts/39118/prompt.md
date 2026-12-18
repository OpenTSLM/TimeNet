# seqml/verbalts@1.0.0 · Task 39118 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
The description of the variable 1:
The time series has a quad and down trend.
There is a high frequency component with a period of 32.
There is a single peak at beginning.The middle part has a single peak.The end part has a sag.
There is 4 season cycle.
The variable 2 is the flip of variable 1 along x-axis.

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
