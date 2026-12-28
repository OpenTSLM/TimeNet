# Task 2

A localization task whose answers are annotations. Their names and times are only in the reply.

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
Locate the onset and the noise.
Answer with the time of each event, one per line, such as "1-2 s" or "at 5 s". If there are none, answer "No events".
```

## Target

```text
onset (at 1.5 s)
noise (3-4 s)
```
