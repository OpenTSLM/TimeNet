# leochen085/slip@1.0.0 · Task 1873397 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: maus
```

<!-- signal: s00, 388 steps, 388 values -->
![s00](signal-1-s00.svg)

```text
    Channel s00: SLIP sensor series.
```

<!-- signal: s01, 388 steps, 388 values -->
![s01](signal-2-s01.svg)

```text
    Channel s01: SLIP sensor series.
```

<!-- signal: s02, 388 steps, 388 values -->
![s02](signal-3-s02.svg)

```text
    Channel s02: SLIP sensor series.
```

## Target

```text
Six-second multimodal physiological recordings at 65 Hz, including Photoplethysmography, Electrocardiogram, and Galvanic Skin Response, collected during N-back tasks to capture mental workload variations and model short-term cognitive dynamics. For Photoplethysmography, The readings has high noise. For Electrocardiogram, The series shows a long cycle with a period of about 360 steps. From above information, one can see the subject exhibits moderate mental workload and poor sleep quality, indicating a fatigued condition during task performance.
```
