# Task 1

Upper-case letter markers, and a reply that gives only the marker.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.UPPER_LETTERS, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.MARKER), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  age_band: 38-52
  Source: Axivity AX3
    placement: dominant wrist
```

<!-- signal: x, 10-20 s, 1000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 10-20 s.
      axis_note: x points along the forearm
```

<!-- signal: y, 10-20 s, 1000 values -->
![y](signal-2-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

<!-- signal: z, 10-20 s, 1000 values -->
![z](signal-3-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 10-20 s.
```

```text
Context:
  instructions: Use only the acceleration.
Question: Which label matches the input?
Label set: walmsley_2020: Movement behavior.
Options:
  - A) light: Waking behavior below 3 METs that is not sedentary behavior.
  - B) moderate-vigorous: All behavior at 3 METs or more.
  - C) sedentary: Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture.
  - D) sleep: Non-waking behavior.
Answer with the letter of one option.
```

## Target

```text
D
```
