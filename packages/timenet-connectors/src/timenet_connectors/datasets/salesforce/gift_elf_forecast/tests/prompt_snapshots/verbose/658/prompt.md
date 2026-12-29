# Task 658

The horizon of the original authors: the last week before their first test week.

`salesforce/gift-elf-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: elf
```

<!-- signal: load, 37900800-39744000 s, 512 values -->
![load](signal-1-load.svg)

```text
    Channel load: National electricity load, unit MWh, 0.000277778 Hz, 37900800-39744000 s.
```

```text
Forecast the next 168 values of the hourly national electricity load of Panama.
```

## Target

```text
39744000-40348800 s
```
