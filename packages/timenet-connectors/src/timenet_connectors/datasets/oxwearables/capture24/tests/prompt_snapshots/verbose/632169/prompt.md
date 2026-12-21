# Task 632169

Activity type, P101: 10 s of sleep, 23.3 h into the recording. Sleep is the most common class of the test split, at about a third of its windows.

`oxwearables/capture24@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 10 s window.
Record 1:
  Source: Axivity AX3
    placement: dominant wrist
```

<!-- signal: x, 83810-83820 s, 1000 values -->
![x](signal-1-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 83810-83820 s.
```

<!-- signal: y, 83810-83820 s, 1000 values -->
![y](signal-2-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 83810-83820 s.
```

<!-- signal: z, 83810-83820 s, 1000 values -->
![z](signal-3-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 83810-83820 s.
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
Answer with one label (household-chores, sports, ...).
```

## Target

```text
sleep
```
