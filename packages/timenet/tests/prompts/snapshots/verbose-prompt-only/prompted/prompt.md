# Task 2

A task whose own prompt lists the options and says how to answer, as TSAQA prompts do, so the renderer adds neither.

`VerbosePromptRenderer(options=OptionSettings(show=False, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=False)`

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
What is the subject doing? Choose one of: light, moderate-vigorous, sedentary, sleep. Answer with the label only.
Label set: walmsley_2020: Movement behavior.
```

## Target

```text
sleep
```
