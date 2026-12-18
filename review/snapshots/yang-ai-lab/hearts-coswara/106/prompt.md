# yang-ai-lab/hearts-coswara@1.0.0 · Task 106 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cough (Cough):
    True
  fever (Fever):
    False
  cold (Cold):
    True
  diarrhoea (Diarrhoea):
    False
  loss_of_smell (Loss of smell):
    False
  mp (Muscle pain):
    False
  st (Sore throat):
    True
  bd (Breathing difficulty):
    False
  ftg (Fatigue):
    False
  Source: data.signal
```

<!-- signal: audio, 0-4.437333 s, 212992 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-4.437333 s.
```

```text
Analyze the cough audio in the signal 'audio' and the subject's symptoms to classify the subject as either healthy or covid positive.

Symptoms: Cough: yes, Fever: no, Cold: yes, Diarrhoea: no, Loss of smell: no, Muscle pain: no, Sore throat: yes, Breathing difficulty: no, Fatigue: no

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
covid_positive
```
