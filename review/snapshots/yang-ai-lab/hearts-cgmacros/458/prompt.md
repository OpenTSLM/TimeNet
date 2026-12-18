# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 458 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_time (When the meal the task asks about started.) (at 3600 s)
  meal_type (at 3600 s): Breakfast
  calories (at 3600 s): 712.0 kcal
  carbs (at 3600 s): 66.0 g
  protein (at 3600 s): 22.0 g
  fat (at 3600 s): 42.0 g
  fiber (at 3600 s): 0.0 g
  Source: window_df
```

<!-- signal: Libre GL, 0-3600 s, 60 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-3600 s.
```

```text
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' (CGM, mg/dL) with the timestamp of each reading.
A meal event occurred at 2024-01-28 07:43:00. The information for this meal is: Timestamp: 2024-01-28 07:43:00, Meal Type: Breakfast, Calories: 712.0, Carbs: 66.0, Protein: 22.0, Fat: 42.0, Fiber: 0.0.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 3600-5400 s, 30 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 3600-5400 s.
```
