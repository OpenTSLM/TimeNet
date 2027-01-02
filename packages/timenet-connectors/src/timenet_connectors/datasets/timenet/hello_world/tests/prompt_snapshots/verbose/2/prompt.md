# Task 2

The same two channels, from a Record with the annotation `cohort: A`. It stands for the answer tasks, whose target holds a rationale.

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cohort: A
  Source: Synthetic generator
```

<!-- signal: a, 0-1 s, 16 values -->
![a](signal-1-a.svg)

```text
    Channel a: Sine, 16 Hz, 0-1 s.
```

<!-- signal: b, 0-1 s, 16 values -->
![b](signal-2-b.svg)

```text
    Channel b: Cosine, 16 Hz, 0-1 s.
```

```text
What rhythm?
```

## Target

```text
The peaks repeat once per cycle at a constant interval.

Normal.
```
