# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 275 · TemporalLocalizationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: window_df
```

<!-- signal: Libre GL, 0-6780.000001 s, 36 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0-6780.000001 s.
```

```text
The continuous glucose monitors (CGM) data for this subject is provided as the signal 'Libre GL', which holds the glucose values (mg/dL); its time axis gives the time of each reading in whole minutes from the start of the window. There is exactly one meal event in this 2-hour window. Please analyze the CGM data and output your final answer as a JSON object without any other text in the following format:
{
    "meal_timestamp": [float, timestamp (in minutes) when the meal starts]
}
```

## Target

```text
240000000 µs
```
