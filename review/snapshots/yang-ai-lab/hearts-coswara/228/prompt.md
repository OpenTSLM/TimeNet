# yang-ai-lab/hearts-coswara@1.0.0 · Task 228 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: data.signal
```

<!-- signal: audio, 0-8.533333 s, 409600 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-8.533333 s.
```

```text
Analyze the speech audio in the signal 'audio'.

Based on the sound of the speech, classify the subject as either healthy or covid positive.

Output your classification in JSON format:
{
    "prediction": "healthy" or "covid_positive"
}
Options:
  - healthy
  - covid_positive
Answer with one label (healthy, covid_positive).
```

## Target

```text
covid_positive
```
