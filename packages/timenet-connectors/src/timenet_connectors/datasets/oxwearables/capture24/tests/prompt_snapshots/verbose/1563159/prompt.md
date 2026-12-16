# Task 1563159

Movement behavior, the same walking window as task 628397. Each window gives one task per label set, so the pair shows both label sets on the same values.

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
Label set: walmsley_2020: Movement behavior: sleep, sedentary, light or moderate-vigorous activity, as in the Walmsley2020 scheme (Walmsley et al., 2020). The MET values are a guide. The label dictionary of the release gives the class of each raw label.
Options:
  - light: Waking behavior that is neither sedentary nor moderate-vigorous, such as standing, slow walking or household chores. Most of it is below 3 METs.
  - moderate-vigorous: Behavior with high energy use, such as brisk walking, cycling or sports. Most of it is above 3 METs.
  - sedentary: Waking behavior in a sitting, lying or reclining posture with low energy use, such as sitting at a desk, watching TV or driving.
  - sleep: Non-waking behavior.
Answer with one label (moderate-vigorous, sleep, ...).
```

## Target

```text
light
```
