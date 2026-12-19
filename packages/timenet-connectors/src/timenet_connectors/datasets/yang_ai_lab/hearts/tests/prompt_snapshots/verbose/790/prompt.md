# Task 790

Cough audio and selected symptoms are supplied together.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cough (Cough):
    True
  fever (Fever):
    False
  cold (Cold):
    False
  diarrhoea (Diarrhoea):
    False
  loss_of_smell (Loss of smell):
    False
  mp (Muscle pain):
    False
  st (Sore throat):
    False
  bd (Breathing difficulty):
    False
  ftg (Fatigue):
    False
  Source: data.signal
```

<!-- signal: audio, 0-1.877333 s, 90112 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-1.877333 s.
```

```text
Analyze the cough audio in the signal 'audio' and the subject's symptoms to classify the subject as either healthy or covid positive.

Symptoms: Cough: yes, Fever: no, Cold: no, Diarrhoea: no, Loss of smell: no, Muscle pain: no, Sore throat: no, Breathing difficulty: no, Fatigue: no

Based on the sound of the cough and the symptoms, classify the subject as either healthy or covid positive.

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
healthy
```
