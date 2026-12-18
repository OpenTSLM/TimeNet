# time-mqa/tsqa@1.0.0 · Task 78236 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: TSQA
```

<!-- signal: series, 9 steps, 9 values -->
![series](signal-1-series.svg)

```text
    Channel series: Series.
```

```text
The CFO’s comments during VALE's recent earnings call were: "nan".
Additionally, the historical return of VALE two weeks prior to the earnings call was <series 1>.
Your goal is to predict whether VALE's stock price and return will increase or decrease the day after the earnings call.
```

## Target

```text
[-0.022271747728945024, 'down']
```
