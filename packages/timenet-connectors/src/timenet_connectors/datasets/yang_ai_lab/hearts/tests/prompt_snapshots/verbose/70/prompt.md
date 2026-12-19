# Task 70

The two glucose percentages are given in the requested order below and above range.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: cgm
```

<!-- signal: Libre GL, 0-951240.000001 s, 15840 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0-951240.000001 s.
```

```text
Predict time_below_and_above_range (%).
The continuous glucose monitors (CGM) data for this subject is provided as the signal 'Libre GL', which holds the glucose values (mg/dL) with the time of each reading. Calculate percentage of time CGM is below and above normal range (70 - 180 mg/dL). Please calculate and output your final answer as a JSON object without any other text in the following format:
{
    "below": [float, percentage of time CGM < 70 mg/dL],
    "above": [float, percentage of time CGM > 180 mg/dL]
}
```

## Target

```text
1.7109
9.5391
```
