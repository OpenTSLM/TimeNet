# Task 2

A multi-label task with number markers and no bullet. The reply gives one marker per line.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.NONE, marker=OptionMarker.NUMBERS, marker_separator=OptionMarkerSeparator.DOT, reply_format=OptionReplyFormat.MARKER), render_answer_instructions=True)`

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
![x](test_renderer_snapshot%5Bverbose-number-markers-multi-label%5D%5Bsignal-1-x%5D.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](test_renderer_snapshot%5Bverbose-number-markers-multi-label%5D%5Bsignal-2-y%5D.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: z, 10-20 s, 1000 values -->
![z](test_renderer_snapshot%5Bverbose-number-markers-multi-label%5D%5Bsignal-3-z%5D.svg)

```text
Context:
  instructions: Use only the acceleration.
Question: Which label matches the input?
Label set: walmsley_2020: Movement behavior.
Options:
  1. light: Waking behavior below 3 METs that is not sedentary behavior.
  2. moderate-vigorous: All behavior at 3 METs or more.
  3. sedentary: Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture.
  4. sleep: Non-waking behavior.
Answer with the number of every option that applies, one per line.
```

## Target

```text
4
1
```
