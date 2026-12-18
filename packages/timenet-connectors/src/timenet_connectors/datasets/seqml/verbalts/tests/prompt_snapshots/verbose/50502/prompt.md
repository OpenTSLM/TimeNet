# Task 50502

Two synthetic channels are generated from one caption.

`seqml/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
The description of the variable 1:
The trend type is quad.The trend direction is down.
There is a high frequency component with a period of 32.
There is a season of 1.
Double peaks at beginning area.There is a sag at end.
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
