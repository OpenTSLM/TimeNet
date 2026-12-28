# Task 2

A localization task whose answers are annotations, so the reply gives the name and the time of each.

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

```text
Locate the knock and the shake.
Answer with the name and the time of each event, one per line, such as "<name> (1-2 s)" or "<name> (at 5 s)". If there are none, answer "No events".
```

## Target

```text
knock (at 3 s)
shake (12-14 s)
```
