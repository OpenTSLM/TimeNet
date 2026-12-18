# seqml/verbalts@1.0.0 · Task 16665 · TSGenerationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
The trend is quad and down.
A single peak at middle area.A sag at end area.
The season cycle is 1.
The time series has a high frequency signal of 64 frequencies.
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
