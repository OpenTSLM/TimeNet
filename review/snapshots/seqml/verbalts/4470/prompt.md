# seqml/verbalts@1.0.0 · Task 4470 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
There are double peaks at beginning.A single peak at middle area.There is a single peak at end.
The time series has a exp and up trend.
There is a high frequency component with a period of 16.
There is 1 season cycle.
```

## Target

```text
Record 1:
  Source: VerbalTS synthetic_u
```

<!-- signal: variable 1, 128 steps, 128 values -->
![variable 1](signal-1.svg)

```text
    Channel variable 1: Synthetic generated variable.
```
