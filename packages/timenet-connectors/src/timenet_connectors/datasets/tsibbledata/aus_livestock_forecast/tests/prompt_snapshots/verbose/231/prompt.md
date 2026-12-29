# Task 231

The longest history of its series.

`tsibbledata/aus-livestock-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 496 steps.
Record 1:
  Source: tsibbledata/aus_livestock
```

<!-- signal: animals_slaughtered, 496 steps, 496 values -->
![animals_slaughtered](signal-1-animals_slaughtered.svg)

```text
    Channel animals_slaughtered: Monthly slaughtered animals.
```

```text
Forecast the next 16 values of the monthly number of slaughtered animals of one kind in one Australian state or territory.
```

## Target

```text
steps 496-512
```
