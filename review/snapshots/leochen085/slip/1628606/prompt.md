# leochen085/slip@1.0.0 · Task 1628606 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: ppg_ecg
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

## Target

```text
Six-second cardiovascular observations, captured at a 65 Hz rate, incorporating Photoplethysmography and Electrocardiogram, were gathered during periods of rest and physical activity. These observations are geared towards advancing cuff-less blood pressure assessment and arterial dynamics modeling. Photoplethysmography data is marked by high noise, and Electrocardiogram readings show a reduction from 76 to 152, and another from 114 to 190. The series presents a significant long-term cycle with a recurrence every 360 steps. The subject underwent a hypertensive crisis during the study period.
```
