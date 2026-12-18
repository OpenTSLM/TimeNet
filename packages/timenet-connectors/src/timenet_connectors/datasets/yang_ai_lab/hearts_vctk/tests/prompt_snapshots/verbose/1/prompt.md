# Task 1

Check the resampled microphone signal and the requested speech direction.

`yang-ai-lab/hearts-vctk@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: waveform
```

<!-- signal: audio, 0-2.894437 s, 46311 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 16000 Hz, 0-2.894437 s.
```

```text
A raw audio waveform is provided as the signal 'audio'. This is a mono audio signal sampled at 16000 Hz. The waveform may be playing forward (normal) or time-reversed (backward). Speaker: p361. Determine whether the waveform is playing in the forward direction or has been time-reversed. Output your final answer as a JSON object without any other text, in the following format:
{
    "direction": "[forward|reversed]",
    "reason": "[explanation of your choice]"
}
Options:
  - forward
  - reversed
Answer with one label (forward, reversed).
```

## Target

```text
forward
```
