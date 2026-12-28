# Task 2

An exhaustive localization task for a recording without an event.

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
Where are the seizures in this recording?
Answer with the time of each event, one per line, such as "1-2 s" or "at 5 s". If there are none, answer "No events".
```

## Target

```text
No events
```
