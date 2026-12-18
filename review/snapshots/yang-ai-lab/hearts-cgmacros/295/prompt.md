# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 295 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 18180 s): Lunch
  calories (at 18180 s): 1180.0 kcal
  carbs (at 18180 s): 81.0 g
  protein (at 18180 s): 88.0 g
  fat (at 18180 s): 54.5 g
  fiber (at 18180 s): 18.0 g
  meal_type (at 36960 s): Dinner
  calories (at 36960 s): 972.0 kcal
  carbs (at 36960 s): 122.0 g
  protein (at 36960 s): 39.0 g
  fat (at 36960 s): 64.0 g
  fiber (at 36960 s): 8.0 g
  meal_time (When the meal the task asks about started.) (at 1242900 s)
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-218820.000001 s, 949 values -->
![Libre GL](../286/signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0-218820.000001 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 1239300-1242900 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 1239300-1242900 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2024-02-11 17:25:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 1242900-1244700 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 1242900-1244700 s.
```
