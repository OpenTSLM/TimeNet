# Task 4128

A state: specimens positive for influenza A.

`salesforce/gift-cdc-fluview-who-nrevss-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 86486400 s window.
Record 1:
  Source: cdc_fluview_who_nrevss
```

<!-- signal: influenza_a, 0-86486400 s, 143 values -->
![influenza_a](signal-1-influenza_a.svg)

```text
    Channel influenza_a: Specimens positive for influenza A, without H3N2v, 1.65344e-06 Hz, 0-86486400 s.
```

```text
Forecast the next 16 values of the weekly number of respiratory specimens that tested positive for influenza A in the United States or in one part of it, without the variant virus H3N2v.
```

## Target

```text
86486400-96163200 s
```
