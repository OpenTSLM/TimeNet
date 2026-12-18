# leochen085/slip@1.0.0 · Task 1673504 · AnswerTask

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
Six-second cardiovascular recordings at 65 Hz, including Photoplethysmography and Electrocardiogram, collected under rest and exercise to support cuff-less blood pressure estimation and arterial dynamics modeling. For Photoplethysmography, The readings also has a trend of decrease from 114 to 190,. The readings has high noise. The subject has hypertension stage 2.
```
