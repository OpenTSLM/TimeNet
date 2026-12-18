# Task 549

The masked input and the held-out glucose readings appear in separate sections.

`yang-ai-lab/hearts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cgm_mask (The stretch whose glucose readings the release zeroed and asks the model to impute.) (720-2520 s)
  Source: window_df
```

<!-- signal: Calories (Activity), 0-7200 s, 120 values -->
![Calories (Activity)](signal-1.svg)

```text
    Channel Calories (Activity): Activity calories, unit kcal, 0.0166667 Hz, 0-7200 s.
```

<!-- signal: Libre GL, 0-7200 s, 120 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-7200 s.
```

```text
The CGM (continuous glucose monitoring) and activity calories consumption data for this subject is provided as the signals 'Libre GL' (CGM, mg/dL) and 'Calories (Activity)' (estimation of calories burned in the past minute by a smartwatch), with the timestamp of each reading.
In this 2-hour window, a 30-min segment of CGM readings is corrupted (set to 0), start from 2020-06-12 09:54:00 and end at 2020-06-12 10:23:00. Please impute the missing CGM values in this segment using the calories and remaining CGM data. Then return your imputed values in order as a list.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 720-2520 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 720-2520 s.
```
