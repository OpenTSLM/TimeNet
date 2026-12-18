# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 326 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 9960 s): snack
  calories (at 9960 s): 280.0 kcal
  carbs (at 9960 s): 38.0 g
  protein (at 9960 s): 4.0 g
  fat (at 9960 s): 12.0 g
  fiber (at 9960 s): 480.0 g
  meal_type (at 83100 s): Breakfast
  calories (at 83100 s): 448.0 kcal
  carbs (at 83100 s): 66.0 g
  protein (at 83100 s): 22.0 g
  fat (at 83100 s): 10.5 g
  fiber (at 83100 s): 0.0 g
  meal_type (at 97260 s): snack
  calories (at 97260 s): 460.0 kcal
  carbs (at 97260 s): 45.0 g
  protein (at 97260 s): 12.0 g
  fat (at 97260 s): 23.0 g
  fiber (at 97260 s): 230.0 g
  meal_type (at 166800 s): Breakfast
  calories (at 166800 s): 608.0 kcal
  carbs (at 166800 s): 66.0 g
  protein (at 166800 s): 66.0 g
  fat (at 166800 s): 10.5 g
  fiber (at 166800 s): 0.0 g
  meal_type (at 183240 s): snack
  calories (at 183240 s): 220.0 kcal
  carbs (at 183240 s): 19.0 g
  protein (at 183240 s): 7.0 g
  fat (at 183240 s): 13.0 g
  fiber (at 183240 s): 510.0 g
  meal_time (When the meal the task asks about started.) (at 693180 s)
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

<!-- signal: Libre GL, 689580-693180 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 689580-693180 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2023-07-22 09:45:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 693180-694980 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 693180-694980 s.
```
