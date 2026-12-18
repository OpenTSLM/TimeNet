# yang-ai-lab/hearts-coswara@1.0.0 · Task 9 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: data.signal
```

<!-- signal: audio, 0-14.250666 s, 684032 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-14.250666 s.
```

```text
Analyze the audio in the signal 'audio'.

Classify the audio as one of the following categories:
- speech: spoken words or sounds like counting or vowels
- cough: coughing sounds
- breathing: breathing sounds (deep or shallow)

Output your classification in JSON format:
{
    "prediction": "speech" or "cough" or "breathing"
}
Options:
  - speech
  - cough
  - breathing
Answer with one label (speech, cough, ...).
```

## Target

```text
breathing
```
