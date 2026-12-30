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
Describe the trend, seasonal cycles, high-frequency components and local features of variable 1. Explain how variable 2 relates to variable 1.
```

## Target

```text
The high-frequency component completes 32 cycles across the window.
The seasonal component completes 2 cycles across the window.
Variable 1 has a downward linear trend.
At the beginning, there is a single peak.
In the middle, there is a sag.
At the end, there is a single peak.
Variable 2 is variable 1 in reverse time order.
```
