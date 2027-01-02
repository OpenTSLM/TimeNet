# Task 5

A 0.25 s window of the sine at the onset of the wave. It stands for the windowed tasks, which see only part of a Signal.

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 0.25 s window.
Record 1:
  Source: Synthetic generator
```

<!-- signal: a, 0.5-0.75 s, 4 values -->
![a](signal-1-a.svg)

```text
    Channel a: Sine, 16 Hz, 0.5-0.75 s.
```

```text
Question: Which label matches the input?
Label set: event
Options:
  - onset: The moment the wave starts.
  - offset
Answer with one label (onset, offset).
```

## Target

```text
onset
```
