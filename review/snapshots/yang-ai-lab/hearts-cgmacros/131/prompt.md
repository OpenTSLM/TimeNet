# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 131 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: window_df
```

<!-- signal: Libre GL, 0-967500 s, 16125 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-967500 s.
```

```text
Predict fasting_glucose (mg/dl).
The continuous glucose monitors (CGM) data for this subject is provided as the signal 'Libre GL', which holds the glucose values (mg/dL) with the timestamp of each reading. Your task is to predict the subject's fasting blood glucose value (in mg/dL) based on the entire CGM time series. Please output your final prediction as a JSON object without any other text in the following format:
{
    "fasting_glu": [float, fasting blood glucose value in mg/dL]
}
```

## Target

```text
98.0
```
