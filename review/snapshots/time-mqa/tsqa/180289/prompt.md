# time-mqa/tsqa@1.0.0 · Task 180289 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 24 steps, 24 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
Which of the following best describes the volatility in the data points <series 1>? a) High volatility b) Moderate volatility c) Low volatility
```

## Target

```text
c) Low volatility. The data points change gradually over time without large swings, indicating low volatility as values are close to each other, creating a relatively smooth pattern.
```
