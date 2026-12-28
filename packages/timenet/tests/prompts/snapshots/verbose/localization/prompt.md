# Task 2

A localization task with a point on one channel and an interval of the whole Record as its answers.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Axivity AX3
```

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

<!-- signal: y, 0-30 s, 3000 values -->
![y](signal-2-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
When does the subject take a step?
Answer with the time of each event, one per line, such as "1-2 s" or "at 5 s". If there are none, answer "No events".
```

## Target

```text
x: at 1.234567 s
2-4 s
```
