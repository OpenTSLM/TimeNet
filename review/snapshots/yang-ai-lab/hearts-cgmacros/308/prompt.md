# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 308 · ForecastingTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_type (at 960 s): snack
  calories (at 960 s): 120.0 kcal
  carbs (at 960 s): 23.0 g
  protein (at 960 s): 7.0 g
  fat (at 960 s): 1.0 g
  fiber (at 960 s): 11.0 g
  meal_type (at 45720 s): breakfast
  calories (at 45720 s): 448.0 kcal
  carbs (at 45720 s): 66.0 g
  protein (at 45720 s): 22.0 g
  fat (at 45720 s): 10.5 g
  fiber (at 45720 s): 0.0 g
  meal_type (at 56880 s): lunch
  calories (at 56880 s): 830.0 kcal
  carbs (at 56880 s): 92.0 g
  protein (at 56880 s): 17.0 g
  fat (at 56880 s): 42.0 g
  fiber (at 56880 s): 10.0 g
  meal_type (at 81120 s): snack
  calories (at 81120 s): 34.0 kcal
  carbs (at 81120 s): 6.0 g
  protein (at 81120 s): 2.0 g
  fat (at 81120 s): 0.0 g
  fiber (at 81120 s): 2.0 g
  meal_type (at 132960 s): breakfast
  calories (at 132960 s): 608.0 kcal
  carbs (at 132960 s): 66.0 g
  protein (at 132960 s): 66.0 g
  fat (at 132960 s): 10.5 g
  fiber (at 132960 s): 0.0 g
  meal_type (at 144300 s): lunch
  calories (at 144300 s): 435.0 kcal
  carbs (at 144300 s): 16.0 g
  protein (at 144300 s): 66.0 g
  fat (at 144300 s): 14.0 g
  fiber (at 144300 s): 4.0 g
  meal_time (When the meal the task asks about started.) (at 478620 s)
  Source: reference_cgm_df
```

<!-- signal: Libre GL, 0-187260 s, 3121 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-187260 s.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 475020-478620 s, 60 values -->
![Libre GL](signal-2.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 475020-478620 s.
```

```text
The CGM (continuous glucose monitoring) data for this subject's first three days is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'reference_cgm_df', with the timestamp of each reading.
All meal events for the first three days are provided as annotations on that timeline: at each meal's time, 'meal_type' names the meal and 'calories', 'carbs', 'protein', 'fat' and 'fiber' give its content. These meal events are for your reference.
The CGM data for the 1 hour before the following meal event is provided as the signal 'Libre GL' of source 'window_df'.
A meal event occurred at 2025-03-31 08:56:00.
Please forecast the CGM values for the next 30 minutes (in mg/dL) after the meal starts. Return your forecasted values in order as a list. Make sure there are 30 values.
```

## Target

```text
Record 1:
  Source: HEARTS held-out answer
```

<!-- signal: Libre GL, 478620-480420 s, 30 values -->
![Libre GL](signal-3.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 478620-480420 s.
```
