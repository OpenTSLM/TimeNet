# Task 2

A Signal without unit, rate or span, an enum Signal with its categories, and a rate that the renderer rounds.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: device
    Channel minutes: Step count, 0.0166667 Hz, 0-180 s.
```

<!-- signal: minutes, 0-180 s, 3 values -->
![minutes](test_renderer_snapshot%5Bverbose-channels%5D%5Bsignal-1-minutes%5D.svg)

```text
    Channel stage: Sleep stage, categories awake/deep.
```

<!-- signal: stage, 2 steps, 2 values -->
*Not plotted: dtype enum, value shape ().*

```text
    Channel steps: Step count.
```

<!-- signal: steps, 3 steps, 3 values -->
![steps](test_renderer_snapshot%5Bverbose-channels%5D%5Bsignal-3-steps%5D.svg)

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
