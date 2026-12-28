# Task 2

A localization task on a Signal that is indexed by step.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: pedometer
```

<!-- signal: steps, 3 steps, 3 values -->
![steps](signal-1-steps.svg)

```text
    Channel steps: Step count.
```

```text
Where does the count rise?
Answer with the position of each event, one per line, such as "steps 1-2" or "at step 5". If there are none, answer "No events".
```

## Target

```text
steps: at step 1
steps: steps 0-2
```
