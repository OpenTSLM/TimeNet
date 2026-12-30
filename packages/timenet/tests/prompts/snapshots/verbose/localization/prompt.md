# Task 2

A localization task with a point on one of two channels and an interval on both as its answers.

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
When is the sensor knocked or shaken?
Answer with the time of each event, one per line, such as "1-2 s" or "at 5 s". If an event is only on some channels, name them first, such as "<channel>: 1-2 s". If there are none, answer "No events".
```

## Target

```text
x: at 3 s
12-14 s
```
