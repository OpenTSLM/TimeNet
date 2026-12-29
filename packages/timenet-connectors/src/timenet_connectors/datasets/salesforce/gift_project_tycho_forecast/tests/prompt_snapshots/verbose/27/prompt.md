# Task 27

Weekly cases of a disease in a state.

`salesforce/gift-project-tycho-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 295747200 s window.
Record 1:
  Source: project_tycho
```

<!-- signal: cases, 0-295747200 s, 489 values -->
![cases](signal-1-cases.svg)

```text
    Channel cases: Reported cases of a disease, 1.65344e-06 Hz, 0-295747200 s.
```

```text
Forecast the next 16 values of the weekly number of reported cases of measles in one US state or other state-level area.
```

## Target

```text
295747200-305424000 s
```
