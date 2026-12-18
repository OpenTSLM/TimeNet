# yang-ai-lab/hearts-coswara@1.0.0 · Task 196 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Analyze the subject's symptoms to classify the subject as either healthy or covid positive.

Symptoms: Cough: yes, Fever: no, Cold: yes, Diarrhoea: no, Loss of smell: no, Muscle pain: yes, Sore throat: yes, Breathing difficulty: no, Fatigue: no

Based on the symptoms, classify the subject as either healthy or covid positive.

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
