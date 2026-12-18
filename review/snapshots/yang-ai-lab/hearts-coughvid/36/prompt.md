# yang-ai-lab/hearts-coughvid@1.0.0 · Task 36 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.78 s, 469440 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.78 s.
```

```text
One audio recording is provided as the signal 'audio'. It is a cough audio sampled at 48 kHz. Analyze the audio and determine if a cough is present in the recording.

Output your answer in the following JSON format without any other text:
{
    "has_cough": true/false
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
