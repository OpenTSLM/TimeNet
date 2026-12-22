# Task 261

The meal location is given in seconds from the start of the glucose window.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: window_df
```

<!-- signal: Libre GL, 0-7200 s, 120 values -->
![Libre GL](signal-1.svg)

```text
    Channel Libre GL: Interstitial glucose, unit mg/dl, 0.0166667 Hz, 0-7200 s.
```

```text
The continuous glucose monitor (CGM) data of one subject is given as glucose values in mg/dL, with one reading per minute. There is exactly one meal event in this 2-hour window. Find the time, counted from the start of the window, at which the meal starts.
```

## Target

```text
at 60 s
```
