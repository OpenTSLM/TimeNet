# Task 2

A localization task on a Signal that is indexed by step. The reply does not name the only channel.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: pedometer
```

<!-- signal: steps, 9 steps, 9 values -->
![steps](signal-1-steps.svg)

```text
    Channel steps: Step count.
```

```text
Where does the subject walk?
Answer with the position of each event, one per line, such as "steps 1-3" or "at step 5". The end is excluded, so "steps 1-3" are the steps 1 and 2. If there are none, answer "No events".
```

## Target

```text
steps 2-5
at step 7
```
