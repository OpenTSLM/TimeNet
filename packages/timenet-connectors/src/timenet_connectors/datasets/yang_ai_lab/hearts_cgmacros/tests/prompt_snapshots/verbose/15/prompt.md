# Task 15

Check the glucose classification options and the parent signal window.

`yang-ai-lab/hearts-cgmacros@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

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
The continuous glucose monitors (CGM) data for this subject is provided as the signal 'Libre GL', which holds the glucose values (mg/dL) with the timestamp of each reading. Your task is to predict the disease status based on CGM data. There are 3 different status: normal, prediabetes, and diabetes. Please analyze the entire CGM time series and output your final prediction of disease status as a JSON object without any other text in the following format:
{
    "disease_status": [string, normal|prediabetes|diabetes]
}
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
