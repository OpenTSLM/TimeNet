# Task 15

Check the glucose classification options and the parent signal window.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: window_df
```

<!-- signal: Libre GL, 0-971100 s, 16185 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-971100 s.
```

```text
The continuous glucose monitor (CGM) data of one subject is given as glucose values in mg/dL. Predict the disease status of the subject from the entire CGM time series. There are 3 different statuses: normal, prediabetes, and diabetes.
Label set: disease_status
Options:
  - normal
  - prediabetes
  - diabetes
Answer with one label (normal, prediabetes, ...).
```

## Target

```text
prediabetes
```
