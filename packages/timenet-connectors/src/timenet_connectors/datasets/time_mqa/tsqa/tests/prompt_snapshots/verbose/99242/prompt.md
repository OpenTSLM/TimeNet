# Task 99242

An earnings call excerpt and ten historical returns paired with a text answer.

`time-mqa/tsqa@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 10 steps, 10 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
The CFO’s comments during TSM's recent earnings call were: "looking statements that are subject to significant risks and uncertainties, which could cause actual results to differ materially from those contained in the forward".
Additionally, the historical return of TSM two weeks prior to the earnings call was <series 1>.
Your goal is to predict whether TSM's stock price and return will increase or decrease the day after the earnings call.
```

## Target

```text
[-0.02458218834345327, 'down']
```
