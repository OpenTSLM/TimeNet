# Task 70

The two glucose percentages are given in the requested order below and above range.

`yang-ai-lab/hearts@1.2.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: Libre GL, 0-951240.000001 s, 15840 values -->
![Libre GL](signal-1.svg)

```text
The continuous glucose monitor (CGM) data of one subject is given as glucose values in mg/dL. Calculate the percentage of time that the CGM is below and above the normal range (70 - 180 mg/dL). Give the percentage of time below 70 mg/dL first, then the percentage of time above 180 mg/dL.
Please calculate and output your final answer as a JSON object without any other text in the following format:
{
    "below": [float, percentage of time CGM < 70 mg/dL],
    "above": [float, percentage of time CGM > 180 mg/dL]
}
```

## Target

```text
{"below": 1.7109, "above": 9.5391}
```
