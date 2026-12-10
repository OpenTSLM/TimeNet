# Task 2

A task with its own prompt, and the options not listed. Only the answer instruction follows the prompt.

`VerbosePromptRenderer(options=OptionSettings(show=False, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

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
![x](test_renderer_snapshot%5Bverbose-instruction-only-prompted%5D%5Bsignal-1-x%5D.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](test_renderer_snapshot%5Bverbose-instruction-only-prompted%5D%5Bsignal-2-y%5D.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: z, 10-20 s, 1000 values -->
![z](test_renderer_snapshot%5Bverbose-instruction-only-prompted%5D%5Bsignal-3-z%5D.svg)

```text
Context:
  instructions: Use only the acceleration.
What is the subject doing?
Label set: walmsley_2020: Movement behavior.
Answer with one label.
```

## Target

```text
sleep
```
