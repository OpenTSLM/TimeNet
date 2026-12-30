# Task 2

A forecasting task that shows three contractions and asks for the time of the next one.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  contraction (1-2 s)
  contraction (4-5 s)
  contraction (7-8 s)
  Source: dynamometer
```

<!-- signal: grip, 0-10 s, 1000 values -->
![grip](signal-1-grip.svg)

```text
    Channel grip: Grip force, unit N, 100 Hz, 0-10 s.
```

```text
When does the next contraction happen?
```

## Target

```text
10-11 s
```
