# Task 261

The meal is located in time from the start of the glucose window.

`yang-ai-lab/hearts@1.2.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: Libre GL, 0-7200 s, 120 values -->
![Libre GL](signal-1.svg)

```text
The continuous glucose monitor (CGM) data of one subject is given as glucose values in mg/dL. There is exactly one meal event in this 2-hour window. Find the time, counted from the start of the window, at which the meal starts.
Please analyze the CGM data and output your final answer as a JSON object without any other text in the following format:
{
    "meal_timestamp": [float, timestamp (in minutes) when the meal starts]
}
```

## Target

```text
{"meal_timestamp": 1.0}
```
