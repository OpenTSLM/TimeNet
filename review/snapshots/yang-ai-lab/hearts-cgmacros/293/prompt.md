# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 293 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 9540 s): Lunch
  calories (at 9540 s): 1180.0 kcal
  carbs (at 9540 s): 81.0 g
  protein (at 9540 s): 88.0 g
  fat (at 9540 s): 54.5 g
  fiber (at 9540 s): 18.0 g
  meal_type (at 33300 s): dinner
  calories (at 33300 s): 205.0 kcal
  carbs (at 33300 s): 11.0 g
  protein (at 33300 s): 18.0 g
  fat (at 33300 s): 10.0 g
  fiber (at 33300 s): 4.0 g
  meal_type (at 34920 s): dinner
  calories (at 34920 s): 39.0 kcal
  carbs (at 34920 s): 10.0 g
  protein (at 34920 s): 1.0 g
  fat (at 34920 s): 0.0 g
  fiber (at 34920 s): 1.0 g
  meal_type (at 37800 s): snack
  calories (at 37800 s): 100.0 kcal
  carbs (at 37800 s): 9.0 g
  protein (at 37800 s): 6.0 g
  fat (at 37800 s): 4.0 g
  fiber (at 37800 s): 2.0 g
  meal_type (at 45000 s): snack
  calories (at 45000 s): 80.0 kcal
  carbs (at 45000 s): 1.0 g
  protein (at 45000 s): 0.0 g
  fat (at 45000 s): 0.0 g
  fiber (at 45000 s): 0.0 g
  meal_type (at 81480 s): Breakfast
  calories (at 81480 s): 448.0 kcal
  carbs (at 81480 s): 66.0 g
  protein (at 81480 s): 22.0 g
  fat (at 81480 s): 10.5 g
  fiber (at 81480 s): 0.0 g
  meal_type (at 96000 s): Lunch
  calories (at 96000 s): 830.0 kcal
  carbs (at 96000 s): 92.0 g
  protein (at 96000 s): 17.0 g
  fat (at 96000 s): 42.0 g
  fiber (at 96000 s): 10.0 g
  meal_type (at 121020 s): snack
  calories (at 121020 s): 110.0 kcal
  carbs (at 121020 s): 5.0 g
  protein (at 121020 s): 12.0 g
  fat (at 121020 s): 4.0 g
  fiber (at 121020 s): 0.0 g
  meal_type (at 127320 s): dinner
  calories (at 127320 s): 340.0 kcal
  carbs (at 127320 s): 40.0 g
  protein (at 127320 s): 0.0 g
  fat (at 127320 s): 0.0 g
  fiber (at 127320 s): 0.0 g
  meal_type (at 128520 s): dinner
  calories (at 128520 s): 613.0 kcal
  carbs (at 128520 s): 73.0 g
  protein (at 128520 s): 46.0 g
  fat (at 128520 s): 10.0 g
  fiber (at 128520 s): 1.0 g
  meal_type (at 132360 s): snack
  calories (at 132360 s): 100.0 kcal
  carbs (at 132360 s): 10.0 g
  protein (at 132360 s): 1.0 g
  fat (at 132360 s): 7.0 g
  fiber (at 132360 s): 0.0 g
  meal_type (at 176940 s): Breakfast
  calories (at 176940 s): 608.0 kcal
  carbs (at 176940 s): 66.0 g
  protein (at 176940 s): 66.0 g
  fat (at 176940 s): 10.5 g
  fiber (at 176940 s): 0.0 g
  meal_type (at 188580 s): Lunch
  calories (at 188580 s): 435.0 kcal
  carbs (at 188580 s): 16.0 g
  protein (at 188580 s): 66.0 g
  fat (at 188580 s): 14.0 g
  fiber (at 188580 s): 4.0 g
  meal_type (at 205320 s): dinner
  calories (at 205320 s): 741.0 kcal
  carbs (at 205320 s): 81.0 g
  protein (at 205320 s): 47.0 g
  fat (at 205320 s): 25.0 g
  fiber (at 205320 s): 0.0 g
  meal_time (When the meal the task asks about started.) (at 740580 s)
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-226080 s, 3768 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-226080 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 736980-740580 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 736980-740580 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2024-02-02 22:55:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 740580-742380 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 740580-742380 s.
```
