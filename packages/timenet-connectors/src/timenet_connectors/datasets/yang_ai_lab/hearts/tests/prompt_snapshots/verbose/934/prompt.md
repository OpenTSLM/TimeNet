# Task 934

Check the cough waveform, binary options and detection label.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-8.16 s, 391680 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-8.16 s.
```

```text
One audio recording is given. It is a cough audio sampled at 48 kHz. Analyze the audio and determine if a cough is present in the recording.
Label set: has_cough
Options:
  - true
  - false
Answer with one label (true, false).
```

## Target

```text
false
```
