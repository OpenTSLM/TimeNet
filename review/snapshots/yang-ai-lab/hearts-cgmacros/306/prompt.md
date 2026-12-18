# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 306 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 5760 s): Lunch
  calories (at 5760 s): 1180.0 kcal
  carbs (at 5760 s): 81.0 g
  protein (at 5760 s): 88.0 g
  fat (at 5760 s): 54.5 g
  fiber (at 5760 s): 18.0 g
  meal_type (at 32580 s): Dinner
  calories (at 32580 s): 1038.0 kcal
  carbs (at 32580 s): 108.0 g
  protein (at 32580 s): 46.0 g
  fat (at 32580 s): 45.0 g
  fiber (at 32580 s): 13.0 g
  meal_type (at 35940 s): Dinner
  calories (at 35940 s): 330.0 kcal
  carbs (at 35940 s): 41.0 g
  protein (at 35940 s): 6.0 g
  fat (at 35940 s): 6.0 g
  fiber (at 35940 s): 0.0 g
  meal_type (at 86280 s): Breakfast
  calories (at 86280 s): 448.0 kcal
  carbs (at 86280 s): 66.0 g
  protein (at 86280 s): 22.0 g
  fat (at 86280 s): 10.5 g
  fiber (at 86280 s): 0.0 g
  meal_type (at 99300 s): Lunch
  calories (at 99300 s): 830.0 kcal
  carbs (at 99300 s): 92.0 g
  protein (at 99300 s): 17.0 g
  fat (at 99300 s): 42.0 g
  fiber (at 99300 s): 10.0 g
  meal_type (at 116220 s): Snacks
  calories (at 116220 s): 110.0 kcal
  carbs (at 116220 s): 14.0 g
  protein (at 116220 s): 1.0 g
  fat (at 116220 s): 5.0 g
  fiber (at 116220 s): 1.0 g
  meal_type (at 118140 s): Snacks
  calories (at 118140 s): 80.0 kcal
  carbs (at 118140 s): 19.0 g
  protein (at 118140 s): 1.0 g
  fat (at 118140 s): 0.0 g
  fiber (at 118140 s): 0.0 g
  meal_type (at 121560 s): Dinner
  calories (at 121560 s): 1012.0 kcal
  carbs (at 121560 s): 123.0 g
  protein (at 121560 s): 60.0 g
  fat (at 121560 s): 25.0 g
  fiber (at 121560 s): 4.0 g
  meal_type (at 124620 s): Snacks
  calories (at 124620 s): 1030.0 kcal
  carbs (at 124620 s): 112.0 g
  protein (at 124620 s): 14.0 g
  fat (at 124620 s): 59.0 g
  fiber (at 124620 s): 1.0 g
  meal_type (at 172500 s): Breakfast
  calories (at 172500 s): 608.0 kcal
  carbs (at 172500 s): 66.0 g
  protein (at 172500 s): 66.0 g
  fat (at 172500 s): 10.5 g
  fiber (at 172500 s): 0.0 g
  meal_type (at 186180 s): Lunch
  calories (at 186180 s): 435.0 kcal
  carbs (at 186180 s): 16.0 g
  protein (at 186180 s): 66.0 g
  fat (at 186180 s): 14.0 g
  fiber (at 186180 s): 4.0 g
  meal_type (at 197460 s): Dinner
  calories (at 197460 s): 595.0 kcal
  carbs (at 197460 s): 74.0 g
  protein (at 197460 s): 17.0 g
  fat (at 197460 s): 26.0 g
  fiber (at 197460 s): 6.0 g
  meal_type (at 197700 s): Dinner
  calories (at 197700 s): 798.0 kcal
  carbs (at 197700 s): 73.0 g
  protein (at 197700 s): 31.0 g
  fat (at 197700 s): 43.0 g
  fiber (at 197700 s): 15.0 g
  meal_type (at 213600 s): Snacks
  calories (at 213600 s): 150.0 kcal
  carbs (at 213600 s): 13.0 g
  protein (at 213600 s): 3.0 g
  fat (at 213600 s): 20.0 g
  fiber (at 213600 s): 7.0 g
  meal_time (When the meal the task asks about started.) (at 634740 s)
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-223560 s, 3726 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-223560 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 631140-634740 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 631140-634740 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2023-09-18 18:13:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 634740-636540 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 634740-636540 s.
```
