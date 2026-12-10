# Task 2

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cohort: A
  Source: Synthetic generator
    Channel a: Sine, 16 Hz, 0-1 s.
```

<!-- signal: a, 0-1 s, 16 values -->
![a](test_prompt_snapshots%5Bverbose-2-signal-1-a%5D.svg)

```text
    Channel b: Cosine, 16 Hz, 0-1 s.
```

<!-- signal: b, 0-1 s, 16 values -->
![b](test_prompt_snapshots%5Bverbose-2-signal-2-b%5D.svg)

```text
What rhythm?
```

## Target

```text
The peaks repeat once per cycle at a constant interval.

Normal.
```
