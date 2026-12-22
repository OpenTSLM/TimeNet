# Task 395

The same forecast with the basic renderer. The meal annotation is written as its key alone, without the time. The reply is the signal of the thirty readings.

`yang-ai-lab/hearts@1.1.0` · `BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

<!-- signal: Libre GL, 0-3600 s, 60 values -->
![Libre GL](signal-1.svg)

```text
meal_time
The continuous glucose monitor (CGM) data for the 1 hour before the following meal event is given as glucose values in mg/dL.
A meal event occurred at 2022-03-08 19:32:00. The annotation 'meal_time' marks it.
Forecast the CGM values (in mg/dL) for the 30 minutes after the meal starts, with one value per minute.
```

## Target

<!-- signal: Libre GL, 3600-5400 s, 30 values -->
![Libre GL](signal-2.svg)
