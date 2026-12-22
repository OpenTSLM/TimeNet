# Task 684

The same task with the answer format of the benchmark, whose JSON key is 'prediction'.

`yang-ai-lab/hearts@1.1.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: audio, 0-11.093333 s, 532480 values -->
![audio](signal-1-audio.svg)

```text
One audio recording is given.

Classify the audio as one of the following categories:
- speech: spoken words or sounds like counting or vowels
- cough: coughing sounds
- breathing: breathing sounds (deep or shallow)
Output your classification in JSON format:
{
    "prediction": "speech" or "cough" or "breathing"
}
```

## Target

```text
{"prediction": "breathing"}
```
