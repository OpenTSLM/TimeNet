# Task 15

The longest history of its series.

`tsibbledata/aus-retail-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 256 steps.
Record 1:
  Source: tsibbledata/aus_retail
```

<!-- signal: turnover, 256 steps, 256 values -->
![turnover](signal-1-turnover.svg)

```text
    Channel turnover: Monthly retail turnover in millions of Australian dollars.
```

```text
Forecast the next 16 values of the monthly turnover of one retail industry in one Australian state or territory, in millions of Australian dollars.
```

## Target

```text
steps 256-272
```
