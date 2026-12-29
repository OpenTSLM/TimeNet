# Task 1038

The variant virus H3N2v, which is 0 in most weeks.

`salesforce/gift-cdc-fluview-who-nrevss-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 136080000 s window.
Record 1:
  Source: cdc_fluview_who_nrevss
```

<!-- signal: influenza_a_h3n2v, 0-136080000 s, 225 values -->
![influenza_a_h3n2v](signal-1-influenza_a_h3n2v.svg)

```text
    Channel influenza_a_h3n2v: Specimens positive for the variant influenza virus A(H3N2)v, 1.65344e-06 Hz, 0-136080000 s.
```

```text
Forecast the next 16 values of the weekly number of respiratory specimens that tested positive for the variant influenza virus A(H3N2)v in the United States or in one part of it.
```

## Target

```text
136080000-145756800 s
```
