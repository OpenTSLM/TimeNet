# yang-ai-lab/hearts@1.0.0 · Task 360 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 49860 s): Breakfast
  calories (at 49860 s): 448.0 kcal
  carbs (at 49860 s): 66.0 g
  protein (at 49860 s): 22.0 g
  fat (at 49860 s): 10.5 g
  fiber (at 49860 s): 0.0 g
  meal_type (at 62100 s): Lunch
  calories (at 62100 s): 830.0 kcal
  carbs (at 62100 s): 92.0 g
  protein (at 62100 s): 17.0 g
  fat (at 62100 s): 42.0 g
  fiber (at 62100 s): 10.0 g
  meal_type (at 68940 s): Snacks
  calories (at 68940 s): 192.0 kcal
  carbs (at 68940 s): 0.0 g
  protein (at 68940 s): 7.0 g
  fat (at 68940 s): 0.0 g
  fiber (at 68940 s): 2.0 g
  meal_type (at 75720 s): Dinner
  calories (at 75720 s): 560.0 kcal
  carbs (at 75720 s): 47.0 g
  protein (at 75720 s): 21.0 g
  fat (at 75720 s): 32.0 g
  fiber (at 75720 s): 4.0 g
  meal_type (at 83160 s): Snacks
  calories (at 83160 s): 191.0 kcal
  carbs (at 83160 s): 26.0 g
  protein (at 83160 s): 4.0 g
  fat (at 83160 s): 7.0 g
  fiber (at 83160 s): 0.0 g
  meal_type (at 138060 s): Breakfast
  calories (at 138060 s): 608.0 kcal
  carbs (at 138060 s): 66.0 g
  protein (at 138060 s): 66.0 g
  fat (at 138060 s): 10.5 g
  fiber (at 138060 s): 0.0 g
  meal_type (at 151920 s): Lunch
  calories (at 151920 s): 435.0 kcal
  carbs (at 151920 s): 16.0 g
  protein (at 151920 s): 66.0 g
  fat (at 151920 s): 14.0 g
  fiber (at 151920 s): 4.0 g
  meal_type (at 170520 s): Snacks
  calories (at 170520 s): 85.0 kcal
  carbs (at 170520 s): 21.0 g
  protein (at 170520 s): 2.0 g
  fat (at 170520 s): 0.0 g
  fiber (at 170520 s): 1.0 g
  meal_time (When the meal the task asks about started.) (at 734220 s)
  meal_type (at 734220 s): Breakfast
  calories (at 734220 s): 268.0 kcal
  carbs (at 734220 s): 24.0 g
  protein (at 734220 s): 22.0 g
  fat (at 734220 s): 10.5 g
  fiber (at 734220 s): 0.0 g
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-186480 s, 3108 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-186480 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 730620-734220 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 730620-734220 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2019-11-24 08:09:00. The information for this meal is: Timestamp: 2019-11-24 08:09:00, Meal Type: Breakfast, Calories: 268.0, Carbs: 24.0, Protein: 22.0, Fat: 10.5, Fiber: 0.0.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 734220-736020 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 734220-736020 s.
```
