# Task 7

Specimens tested in the whole country, with summers without reports in the history.

`salesforce/gift-cdc-fluview-who-nrevss-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 143942400 s window.
Record 1:
  Source: cdc_fluview_who_nrevss
```

<!-- signal: total_specimens, 0-143942400 s, 238 values -->
![total_specimens](signal-1-total_specimens.svg)

```text
    Channel total_specimens: Specimens tested for influenza, 1.65344e-06 Hz, 0-143942400 s.
```

```text
Forecast the next 16 values of the weekly number of respiratory specimens tested for influenza in the United States or in one part of it.
```

## Target

```text
143942400-153619200 s
```
