# Task 628397

Activity type, test participant P101: 10 s of walking, 9.6 h into a day-long recording from the dominant wrist. It stands for the windows with regular movement.

`oxwearables/capture24@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  Source: Axivity AX3
    placement: dominant wrist
```

<!-- signal: x, 34730-34740 s, 1000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 34730-34740 s.
```

<!-- signal: y, 34730-34740 s, 1000 values -->
![y](signal-2-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 34730-34740 s.
```

<!-- signal: z, 34730-34740 s, 1000 values -->
![z](signal-3-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 34730-34740 s.
```

```text
Question: Which label matches the input?
Label set: willetts_specific_2018: Activity type, in the 10 classes of the WillettsSpecific2018 scheme (Willetts et al., 2018).
Options:
  - bicycling
  - household-chores
  - manual-work
  - mixed-activity
  - sitting
  - sleep
  - sports
  - standing
  - vehicle
  - walking
Answer with one label (household-chores, sleep, ...).
```

## Target

```text
walking
```
