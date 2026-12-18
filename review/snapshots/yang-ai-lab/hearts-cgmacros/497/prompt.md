# yang-ai-lab/hearts-cgmacros@1.0.0 · Task 497 · ClassificationTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  meal_time (When the meal the task asks about started.) (at 3600 s)
  Source: image_mapping
```

<!-- signal: a.jpg, 1 steps, 1 values -->
*Not plotted: dtype uint8, value shape (1600, 900, 3).*

```text
    Channel a.jpg: RGB image.
```

<!-- signal: b.jpg, 1 steps, 1 values -->
*Not plotted: dtype uint8, value shape (1599, 899, 3).*

```text
    Channel b.jpg: RGB image.
```

<!-- signal: c.jpg, 1 steps, 1 values -->
*Not plotted: dtype uint8, value shape (2048, 1153, 3).*

```text
    Channel c.jpg: RGB image.
```

<!-- signal: d.jpg, 1 steps, 1 values -->
*Not plotted: dtype uint8, value shape (1600, 900, 3).*

```text
    Channel d.jpg: RGB image.
```

```text
  Source: window_df
```

<!-- signal: Libre GL, 0-14460 s, 241 values -->
![Libre GL](signal-5.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-14460 s.
```

```text
The CGM data for the 4 hours around the meal event (1 hour before and 3 hours after) is provided as the signal 'Libre GL' (CGM, mg/dL) of source 'window_df', with the timestamp of each reading. A meal event occurred at 2021-01-30 12:30:00.
The 4 possible meal image options are the image signals a.jpg, b.jpg, c.jpg and d.jpg of source 'image_mapping'.
Your task is to choose which image is most likely this meal based on the CGM data. Please output your final choice as a JSON object without any other text in the following format:
{
    "chosen_image": "a.jpg" # or "b.jpg", "c.jpg", "d.jpg"
}
Options:
  - a.jpg
  - b.jpg
  - c.jpg
  - d.jpg
Answer with one label (a.jpg, b.jpg, ...).
```

## Target

```text
c.jpg
```
