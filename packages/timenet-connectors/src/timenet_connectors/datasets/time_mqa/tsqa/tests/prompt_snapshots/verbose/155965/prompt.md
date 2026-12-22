# Task 155965

Three candidate segments in option order. The question asks which is most volatile.

`time-mqa/tsqa@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 4 steps, 4 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
Record 2:
  Source: TSQA
```

<!-- signal: series, 4 steps, 4 values -->
![series](signal-2-series.svg)

```text
    Channel series: Series.
```

```text
Record 3:
  Source: TSQA
```

<!-- signal: series, 4 steps, 4 values -->
![series](signal-3-series.svg)

```text
    Channel series: Series.
```

```text
Which data segment shows the highest volatility: A) <series 1>, B) <series 2>, C) <series 3>?
```

## Target

```text
B) [29.55, 38.98, 23.37, 1.51]. This segment shows the highest volatility as it contains the most significant fluctuations with a high variance between the largest and smallest values.
```
