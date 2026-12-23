# Task 790

Cough audio and selected symptoms are supplied together.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  cough (Cough, as reported in the Coswara survey.):
    True
  fever (Fever, as reported in the Coswara survey.):
    False
  cold (Cold, as reported in the Coswara survey.):
    False
  diarrhoea (Diarrhoea, as reported in the Coswara survey.):
    False
  loss_of_smell (Loss of smell, as reported in the Coswara survey.):
    False
  muscle_pain (Muscle pain, as reported in the Coswara survey.):
    False
  sore_throat (Sore throat, as reported in the Coswara survey.):
    False
  breathing_difficulty (Breathing difficulty, as reported in the Coswara survey.):
    False
  fatigue (Fatigue, as reported in the Coswara survey.):
    False
  Source: data.signal
```

<!-- signal: audio, 0-1.877333 s, 90112 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-1.877333 s.
```

```text
One audio recording of a cough is given, together with the subject's symptoms.

Symptoms: Cough: yes, Fever: no, Cold: no, Diarrhoea: no, Loss of smell: no, Muscle pain: no, Sore throat: no, Breathing difficulty: no, Fatigue: no

Based on the sound of the cough and the symptoms, classify the subject as either healthy or covid positive.
Label set: covid_status
Options:
  - healthy
  - covid_positive
Answer with one label (healthy, covid_positive).
```

## Target

```text
healthy
```
