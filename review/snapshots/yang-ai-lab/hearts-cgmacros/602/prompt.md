# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 602 · TSEditingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cgm_mask (The stretch whose glucose readings the release zeroed and asks the model to impute.) (4740-6540 s)
  Source: window_df
```

<!-- signal: Libre GL, 0-7200 s, 120 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-7200 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject is provided as the signal 'Libre GL' (CGM, mg/dL) with the timestamp of each reading.
In this 2-hour window, a 30-min segment of CGM readings is corrupted (set to 0), start from 2020-10-06 11:09:00 and end at 2020-10-06 11:38:00. Please impute the missing CGM values in this segment using the remaining CGM data. Then return your imputed values in order as a list.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 4740-6540 s, 30 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 4740-6540 s.
```
