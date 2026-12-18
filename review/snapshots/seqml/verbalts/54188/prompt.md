# seqml/verbalts@1.0.0 · Task 54188 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
The description of the variable 1:
There is a season of 2.
The beginning part has a single peak.A sag at middle area.The end part has double peaks.
The high frequency component in the time series has the period equal to 64.
The trend type is linear.The trend direction is up.
The variable 2 is variable 1 shifted 30 steps forward on the time axis.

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
