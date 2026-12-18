# yang-ai-lab/hearts-coughvid@1.0.0 · Task 151 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-6.12 s, 293760 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-6.12 s.
```

```text
One audio recording is provided as the signal 'audio', which is sampled at 48 kHz. Analyze the audio and determine the most likely diagnosis from the following options:
- upper_infection
- lower_infection
- obstructive_disease
- COVID-19
- healthy_cough

Output your answer in the following JSON format without any other text:
{
    "diagnosis": "diagnosis_option"
}
Options:
  - upper_infection
  - lower_infection
  - obstructive_disease
  - COVID-19
  - healthy_cough
Answer with one label (upper_infection, obstructive_disease, ...).
```

## Target

```text
upper_infection
```
