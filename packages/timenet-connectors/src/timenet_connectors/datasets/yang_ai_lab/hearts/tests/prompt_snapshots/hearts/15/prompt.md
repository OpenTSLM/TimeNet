# Task 15

The same task with the answer format of the benchmark. The reply is the JSON object that the benchmark asks for.

`yang-ai-lab/hearts@1.1.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: Libre GL, 0-971100 s, 16185 values -->
![Libre GL](signal-1.svg)

```text
The continuous glucose monitor (CGM) data of one subject is given as glucose values in mg/dL. Predict the disease status of the subject from the entire CGM time series. There are 3 different statuses: normal, prediabetes, and diabetes.
Please analyze the entire CGM time series and output your final prediction of disease status as a JSON object without any other text in the following format:
{
    "disease_status": [string, normal|prediabetes|diabetes]
}
```

## Target

```text
{"disease_status": "prediabetes"}
```
