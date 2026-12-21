# Task 168186

Classification, test row 185: a gesture of the other class from the same source, so the pair covers both classes.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 150 steps, 150 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: This time series comes from a dataset capturing the hand motion trajectories of actors performing 'Gun' and 'Point' gestures, where the x-axis position of the right hand centroid is recorded to distinguish between drawing a gun and pointing with a finger toward a target.
```

```text
Classify the given time series into one of the categories below.
Respond ONLY with the letter of the correct choice (A, B).

Choices:
A: Gun
B: Point

```

## Target

```text
B
```
