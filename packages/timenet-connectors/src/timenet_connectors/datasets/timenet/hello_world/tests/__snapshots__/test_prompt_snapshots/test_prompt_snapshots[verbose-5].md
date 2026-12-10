# Task 5

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 0.25 s window.
Record 1:
  Source: Synthetic generator
    Channel a: Sine, 16 Hz, 0.5-0.75 s.
```

<!-- signal: a, 0.5-0.75 s, 4 values -->
![a](test_prompt_snapshots%5Bverbose-5-signal-1-a%5D.svg)

```text
Question: Which label matches the input?
Label set: event
Options:
  - onset: The moment the wave starts.
  - offset
Answer with one label.
```

## Target

```text
onset
```
