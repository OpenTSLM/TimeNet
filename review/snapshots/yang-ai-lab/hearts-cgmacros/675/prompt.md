# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 675 · TSEditingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cgm_mask (The stretch whose glucose readings the release zeroed and asks the model to impute.) (5220-7020 s)
  Source: window_df
```

<!-- signal: HR, 0-7200 s, 120 values -->
![HR](signal-1-HR.svg)

```text
    Channel HR: Heart rate, unit bpm, 0.0166667 Hz, 0-7200 s.
```

<!-- signal: Libre GL, 0-7200 s, 120 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-7200 s.
```

```text
The CGM (continuous glucose monitoring) and heart rate (HR, bpm) data for this subject is provided as the signals 'Libre GL' (CGM, mg/dL) and 'HR' (heart rate, beats per minute), with the timestamp of each reading.
In this 2-hour window, a 30-min segment of CGM readings is corrupted (set to 0), start from 2022-02-02 10:47:00 and end at 2022-02-02 11:16:00. Please impute the missing CGM values in this segment using the heart rate and remaining CGM data. Then return your imputed values in order as a list.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 5220-7020 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 5220-7020 s.
```
