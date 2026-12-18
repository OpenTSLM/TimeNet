# Task 3205

The 6 s window of `chb01_04` from 12283 s to 12289 s on the timeline of its case. The seizure starts at 12285 s, so the last 4 s of the window are seizure (`seizure_overlap` 4, two thirds of the window), and it is `seizure`.

`timenet/chbmit-seizure-detection@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  Source: CHB-MIT scalp EEG
```

<!-- signal: C3-P3, 12283-12289 s, 1536 values -->
![C3-P3](signal-1-C3-P3.svg)

```text
    Channel C3-P3: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: C4-P4, 12283-12289 s, 1536 values -->
![C4-P4](signal-2-C4-P4.svg)

```text
    Channel C4-P4: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: CZ-PZ, 12283-12289 s, 1536 values -->
![CZ-PZ](signal-3-CZ-PZ.svg)

```text
    Channel CZ-PZ: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: F3-C3, 12283-12289 s, 1536 values -->
![F3-C3](signal-4-F3-C3.svg)

```text
    Channel F3-C3: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: F4-C4, 12283-12289 s, 1536 values -->
![F4-C4](signal-5-F4-C4.svg)

```text
    Channel F4-C4: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: F7-T7, 12283-12289 s, 1536 values -->
![F7-T7](signal-6-F7-T7.svg)

```text
    Channel F7-T7: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: F8-T8, 12283-12289 s, 1536 values -->
![F8-T8](signal-7-F8-T8.svg)

```text
    Channel F8-T8: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FP1-F3, 12283-12289 s, 1536 values -->
![FP1-F3](signal-8-FP1-F3.svg)

```text
    Channel FP1-F3: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FP1-F7, 12283-12289 s, 1536 values -->
![FP1-F7](signal-9-FP1-F7.svg)

```text
    Channel FP1-F7: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FP2-F4, 12283-12289 s, 1536 values -->
![FP2-F4](signal-10-FP2-F4.svg)

```text
    Channel FP2-F4: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FP2-F8, 12283-12289 s, 1536 values -->
![FP2-F8](signal-11-FP2-F8.svg)

```text
    Channel FP2-F8: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FT10-T8, 12283-12289 s, 1536 values -->
![FT10-T8](signal-12-FT10-T8.svg)

```text
    Channel FT10-T8: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FT9-FT10, 12283-12289 s, 1536 values -->
![FT9-FT10](signal-13-FT9-FT10.svg)

```text
    Channel FT9-FT10: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: FZ-CZ, 12283-12289 s, 1536 values -->
![FZ-CZ](signal-14-FZ-CZ.svg)

```text
    Channel FZ-CZ: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: P3-O1, 12283-12289 s, 1536 values -->
![P3-O1](signal-15-P3-O1.svg)

```text
    Channel P3-O1: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: P4-O2, 12283-12289 s, 1536 values -->
![P4-O2](signal-16-P4-O2.svg)

```text
    Channel P4-O2: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: P7-O1, 12283-12289 s, 1536 values -->
![P7-O1](signal-17-P7-O1.svg)

```text
    Channel P7-O1: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: P7-T7, 12283-12289 s, 1536 values -->
![P7-T7](signal-18-P7-T7.svg)

```text
    Channel P7-T7: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: P8-O2, 12283-12289 s, 1536 values -->
![P8-O2](signal-19-P8-O2.svg)

```text
    Channel P8-O2: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: T7-FT9, 12283-12289 s, 1536 values -->
![T7-FT9](signal-20-T7-FT9.svg)

```text
    Channel T7-FT9: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: T7-P7, 12283-12289 s, 1536 values -->
![T7-P7](signal-21-T7-P7.svg)

```text
    Channel T7-P7: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: T8-P8, 12283-12289 s, 1536 values -->
![T8-P8](signal-22-T8-P8.svg)

```text
    Channel T8-P8: Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

<!-- signal: T8-P8 (2), 12283-12289 s, 1536 values -->
![T8-P8 (2)](signal-23.svg)

```text
    Channel T8-P8 (2): Scalp EEG, unit µV, 256 Hz, 12283-12289 s.
```

```text
Question: Which label matches the input?
Label set: seizure
Options:
  - seizure: The window overlaps a marked seizure by any amount.
  - no seizure: The window overlaps no marked seizure.
Answer with one label (seizure, no seizure).
```

## Target

```text
seizure
```
