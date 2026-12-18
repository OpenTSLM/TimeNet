# yang-ai-lab/hearts-coswara@1.0.0 · Task 120 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cough (Cough):
    True
  fever (Fever):
    True
  cold (Cold):
    True
  diarrhoea (Diarrhoea):
    False
  loss_of_smell (Loss of smell):
    True
  mp (Muscle pain):
    True
  st (Sore throat):
    True
  bd (Breathing difficulty):
    False
  ftg (Fatigue):
    True
  Source: data.signal
```

<!-- signal: audio, 0-2.474666 s, 118784 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-2.474666 s.
```

```text
Analyze the cough audio in the signal 'audio' and the subject's symptoms to classify the subject as either healthy or covid positive.

Symptoms: Cough: yes, Fever: yes, Cold: yes, Diarrhoea: no, Loss of smell: yes, Muscle pain: yes, Sore throat: yes, Breathing difficulty: no, Fatigue: yes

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
