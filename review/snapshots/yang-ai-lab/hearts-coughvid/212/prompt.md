# yang-ai-lab/hearts-coughvid@1.0.0 · Task 212 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.84 s, 472320 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.84 s.
```

```text
One audio recording is provided as the signal 'audio', which is sampled at 48 kHz. Analyze the audio and determine if the subject is healthy.

Healthy is defined as the subject having no underlying health conditions can be recognized from the audio.

Output your answer in the following JSON format without any other text:
{
    "is_healthy": true/false
}
Options:
  - true
  - false
Answer with one label (true, false).
```

## Target

```text
false
```
