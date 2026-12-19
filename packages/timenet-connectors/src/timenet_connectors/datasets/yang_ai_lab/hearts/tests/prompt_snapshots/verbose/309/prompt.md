# Task 309

The forecast follows the reference days and the visible hour before the meal.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 14880 s): Lunch
  calories (at 14880 s): 1180.0 kcal
  carbs (at 14880 s): 81.0 g
  protein (at 14880 s): 88.0 g
  fat (at 14880 s): 54.5 g
  fiber (at 14880 s): 18.0 g
  meal_type (at 27060 s): snack
  calories (at 27060 s): 177.0 kcal
  carbs (at 27060 s): 10.0 g
  protein (at 27060 s): 6.0 g
  fat (at 27060 s): 14.0 g
  fiber (at 27060 s): 60.0 g
  meal_type (at 51600 s): dinner
  calories (at 51600 s): 102.0 kcal
  carbs (at 51600 s): 3.0 g
  protein (at 51600 s): 7.0 g
  fat (at 51600 s): 7.0 g
  fiber (at 51600 s): 100.0 g
  meal_type (at 90720 s): Breakfast
  calories (at 90720 s): 448.0 kcal
  carbs (at 90720 s): 66.0 g
  protein (at 90720 s): 22.0 g
  fat (at 90720 s): 10.5 g
  fiber (at 90720 s): 0.0 g
  meal_type (at 104040 s): Lunch
  calories (at 104040 s): 830.0 kcal
  carbs (at 104040 s): 92.0 g
  protein (at 104040 s): 17.0 g
  fat (at 104040 s): 42.0 g
  fiber (at 104040 s): 10.0 g
  meal_type (at 113640 s): dinner
  calories (at 113640 s): 630.0 kcal
  carbs (at 113640 s): 55.0 g
  protein (at 113640 s): 42.0 g
  fat (at 113640 s): 27.0 g
  fiber (at 113640 s): 1086.0 g
  meal_type (at 176280 s): Breakfast
  calories (at 176280 s): 608.0 kcal
  carbs (at 176280 s): 66.0 g
  protein (at 176280 s): 66.0 g
  fat (at 176280 s): 10.5 g
  fiber (at 176280 s): 0.0 g
  meal_type (at 189120 s): Lunch
  calories (at 189120 s): 435.0 kcal
  carbs (at 189120 s): 16.0 g
  protein (at 189120 s): 66.0 g
  fat (at 189120 s): 14.0 g
  fiber (at 189120 s): 4.0 g
  meal_type (at 208920 s): dinner
  calories (at 208920 s): 1460.0 kcal
  carbs (at 208920 s): 100.0 g
  protein (at 208920 s): 62.0 g
  fat (at 208920 s): 90.0 g
  fiber (at 208920 s): 2300.0 g
  meal_type (at 209640 s): dinner
  calories (at 209640 s): 150.0 kcal
  carbs (at 209640 s): 22.0 g
  protein (at 209640 s): 2.0 g
  fat (at 209640 s): 0.0 g
  fiber (at 209640 s): 15.0 g
  meal_time (When the meal the task asks about started.) (at 641400 s)
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-228480 s, 3808 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-228480 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 637800-641400 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 637800-641400 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2020-10-06 18:42:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 641400-643200 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 641400-643200 s.
```
