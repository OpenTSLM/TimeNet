# Task 1406

The same task with the answer format of the benchmark. The benchmark also asks for a reason, for which the release has no reference.

`yang-ai-lab/hearts@1.1.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: audio, 0-2.894437 s, 46311 values -->
![audio](signal-1-audio.svg)

```text
A raw audio waveform is given. This is a mono audio signal sampled at 16000 Hz. The waveform may be playing forward (normal) or time-reversed (backward). Speaker: p361 (accent: American). Determine whether the waveform is playing in the forward direction or has been time-reversed.
Output your final answer as a JSON object without any other text, in the following format:
{
    "direction": "[forward|reversed]",
    "reason": "[explanation of your choice]"
}
```

## Target

```text
{"direction": "forward"}
```
