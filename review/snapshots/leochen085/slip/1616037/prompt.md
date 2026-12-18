# leochen085/slip@1.0.0 · Task 1616037 · AnswerTask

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
Six-second cardiovascular data at a sampling rate of 65 Hz, featuring Photoplethysmography and Electrocardiogram, collected under conditions of both inactivity and physical activity, aimed at non-invasive estimation of blood pressure and modeling of arterial dynamics. In respect to the Electrocardiogram, the statistical analysis of the sequence indicates a mean value of zero, a standard deviation of 1.36, with the minimum reading of -3.36 observed at position 234, and the maximum reading of 3.09 at position 8. The series demonstrates an ascending pattern from reading 76 to 152, and a further increase from 228 to 304. The subject is identified as having stage 2 hypertension.
```
