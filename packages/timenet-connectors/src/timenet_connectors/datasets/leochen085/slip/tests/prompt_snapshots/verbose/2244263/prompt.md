# Task 2244263

Check WISDM activity options alongside the three motion channels.

`leochen085/slip@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: wisdm
```

<!-- signal: s00, 0-10 s, 300 values -->
![s00](signal-1-s00.svg)

```text
    Channel s00: SLIP evaluation series, 30 Hz, 0-10 s.
```

<!-- signal: s01, 0-10 s, 300 values -->
![s01](signal-2-s01.svg)

```text
    Channel s01: SLIP evaluation series, 30 Hz, 0-10 s.
```

<!-- signal: s02, 0-10 s, 300 values -->
![s02](signal-3-s02.svg)

```text
    Channel s02: SLIP evaluation series, 30 Hz, 0-10 s.
```

```text
Question: Which label matches the input?
Label set: wisdm
Options:
  - sitting
  - chips
  - writing
  - jogging
  - teeth
  - typing
  - kicking
  - stairs
  - clapping
  - catch
  - soup
  - folding
  - walking
  - sandwich
  - pasta
  - drinking
  - dribbling
  - standing
Answer with one label (stairs, clapping, ...).
```

## Target

```text
drinking
```
