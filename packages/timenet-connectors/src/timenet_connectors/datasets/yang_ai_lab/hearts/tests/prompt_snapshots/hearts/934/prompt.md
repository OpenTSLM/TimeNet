# Task 934

The same task with the answer format of the benchmark. The label becomes a JSON boolean.

`yang-ai-lab/hearts@1.1.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: audio, 0-8.16 s, 391680 values -->
![audio](signal-1-audio.svg)

```text
One audio recording is given. It is a cough audio sampled at 48 kHz. Analyze the audio and determine if a cough is present in the recording.
Output your answer in the following JSON format without any other text:
{
    "has_cough": true/false
}
```

## Target

```text
{"has_cough": false}
```
