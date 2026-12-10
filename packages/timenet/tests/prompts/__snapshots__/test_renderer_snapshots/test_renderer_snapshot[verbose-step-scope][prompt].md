# Task 3

A scope in steps of an ordinal Signal, not in seconds.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 2 steps.
Record 1:
  Source: pedometer
    Channel steps: Step count.
```

<!-- signal: steps, 2 steps, 2 values -->
![steps](test_renderer_snapshot%5Bverbose-step-scope%5D%5Bsignal-1-steps%5D.svg)

```text
Question: Which label matches the input?
Label set: walmsley_2020: Movement behavior.
Options:
  - light: Waking behavior below 3 METs that is not sedentary behavior.
  - moderate-vigorous: All behavior at 3 METs or more.
  - sedentary: Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture.
  - sleep: Non-waking behavior.
Answer with one label.
```

## Target

```text
sleep
```
