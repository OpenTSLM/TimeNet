# Task 2

An answer task with a Signal of 30,000 values, so the plot shows a band and the median. The reply holds the rationale and two targets.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Axivity AX3
    Channel x: Wrist acceleration, unit g, 50 Hz, 0-600 s.
```

<!-- signal: x, 0-600 s, 30000 values -->
![x](test_renderer_snapshot%5Bverbose-answer%5D%5Bsignal-1-x%5D.svg)

```text
What is the subject doing?
```

## Target

```text
A slow sway, with two short peaks.

Walking.
Stopping twice.
```
