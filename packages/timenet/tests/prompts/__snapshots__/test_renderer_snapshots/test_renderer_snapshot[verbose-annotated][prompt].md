# Task 2

Every kind of annotation: text lists with and without a span, a span, a time point, a description, and a value with a line break. A Source sits below a Source.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  steps:
    1. sit down
    2. stand up
  events (10-20 s):
    1. step
    2. turn
  Source: left wrist
    placement (Where the device was worn.):
      left wrist
    Source: accelerometer
      range: 8 g
      Channel x: Wrist acceleration, unit g, 100 Hz, 10-20 s.
        spike (11-12 s): big
        stimulus (at 15 s)
        note (11-12 s): line one:
          line two
```

<!-- signal: x, 10-20 s, 1000 values -->
![x](test_renderer_snapshot%5Bverbose-annotated%5D%5Bsignal-1-x%5D.svg)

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
