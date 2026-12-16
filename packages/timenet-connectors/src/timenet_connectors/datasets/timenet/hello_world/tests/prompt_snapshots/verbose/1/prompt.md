# Task 1

A 1 s sine and cosine at 16 Hz from the synthetic generator, classified as a whole Record. It stands for the Record-level classification task.

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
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
Question: Which label matches the input?
Label set: rhythm
Options:
  - normal: A regular wave.
  - abnormal
Answer with one label (normal, abnormal).
```

## Target

```text
normal
```
