# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 180 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: cgm_df
```

<!-- signal: CGM (mg/dL), 0-7200 s, 120 values -->
![CGM (mg/dL)](signal-1.svg)

```text
    Channel CGM (mg/dL): Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-7200 s.
```

```text
Predict postprandial_iauc (mg·min/dl).
The CGM (continuous glucose monitoring) data for 2 hours after a meal is provided as the signal 'CGM (mg/dL)', whose time axis counts the minutes since the meal started.
Please calculate the incremental Area Under the Curve (iAUC) for the postprandial glucose response. Use first CGM value as baseline. Please output your calculated iAUC value as a JSON object without any other text in the following format:
{
    "iauc": [number]
}
```

## Target

```text
1948.070833333332
```
