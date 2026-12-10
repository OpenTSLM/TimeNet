# Task 1

The verbose renderer with its default settings: the Records, Sources and Signals, the label set, and the options as a list.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  age_band: 38-52
  Source: Axivity AX3
    placement: dominant wrist
    Channel x: Wrist acceleration, unit g, 100 Hz, 10-20 s.
      axis_note: x points along the forearm
```

<!-- signal: x, 10-20 s, 1000 values -->
![x](test_renderer_snapshot%5Bverbose-classification%5D%5Bsignal-1-x%5D.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](test_renderer_snapshot%5Bverbose-classification%5D%5Bsignal-2-y%5D.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: z, 10-20 s, 1000 values -->
![z](test_renderer_snapshot%5Bverbose-classification%5D%5Bsignal-3-z%5D.svg)

```text
Context:
  instructions: Use only the acceleration.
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
