# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 205 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: A
```

<!-- signal: Libre GL, 0-14460 s, 241 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-14460 s.
```

```text
Record 2:
  Source: B
```

<!-- signal: Libre GL, 0-14460 s, 241 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-14460 s.
```

```text
You are given two CGM data windows (A and B), each is a 4-hour window (1 hour before and 3 hours after a meal) from two different subjects. Both subjects ate a meal with similar carbohydrate and calorie content, but one subject is normal (non-diabetes) and the other has prediabetes or diabetes. Each CGM window is a record, 'A' and 'B', holding the signal 'Libre GL' (mg/dL) with the timestamp of each reading.

Your task: Based on the CGM data, decide which window (A or B) is from the normal subject and which is from the prediabetes or diabetes subject. Output your answer as a JSON object with the following format (no extra text):
{
    "normal_subject": "A"  # or "B"
}
Options:
  - A
  - B
Answer with one label (A, B).
```

## Target

```text
A
```
