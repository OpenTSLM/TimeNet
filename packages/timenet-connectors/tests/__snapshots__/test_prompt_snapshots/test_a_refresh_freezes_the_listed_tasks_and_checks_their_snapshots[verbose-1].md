# Task 1

`timenet/hello-world@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Synthetic monitor
    Channel a: Sine, 16 Hz, 0-1 s.
```

<!-- signal: a, 0-1 s, 16 values -->
![a](test_a_refresh_freezes_the_listed_tasks_and_checks_their_snapshots%5Bverbose-1-signal-1-a%5D.svg)

```text
    Channel b: Cosine, 16 Hz, 0-1 s.
```

<!-- signal: b, 0-1 s, 16 values -->
![b](test_a_refresh_freezes_the_listed_tasks_and_checks_their_snapshots%5Bverbose-1-signal-2-b%5D.svg)

```text
Question: Which label matches the input?
Options:
  - normal
  - abnormal
Answer with one label.
```

## Target

```text
normal
```
