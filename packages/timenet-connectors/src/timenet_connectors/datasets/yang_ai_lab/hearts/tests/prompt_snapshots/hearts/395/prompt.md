# Task 395

The same forecast for the benchmark, which asks for a list. The reply lists the thirty readings.

`yang-ai-lab/hearts@1.1.0` · `HeartsPromptRenderer(signal_renderer=BasicPromptRenderer(shuffle_options=False, show_options=True))`

## Input

<!-- signal: Libre GL, 0-3600 s, 60 values -->
![Libre GL](signal-1.svg)

```text
meal_time
The continuous glucose monitor (CGM) data for the 1 hour before the following meal event is given as glucose values in mg/dL.
A meal event occurred at 2022-03-08 19:32:00. The annotation 'meal_time' marks it.
Forecast the CGM values (in mg/dL) for the 30 minutes after the meal starts, with one value per minute.
Return your values in order as a list.
```

## Target

```text
[77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.0, 77.93333333333334, 78.86666666666666, 79.8, 80.73333333333333, 81.66666666666667, 82.6, 83.53333333333333, 84.46666666666667, 85.4, 86.33333333333333, 87.26666666666667, 88.2, 89.13333333333333, 90.06666666666666, 91.0, 91.46666666666668, 91.93333333333334, 92.4, 92.86666666666666]
```
