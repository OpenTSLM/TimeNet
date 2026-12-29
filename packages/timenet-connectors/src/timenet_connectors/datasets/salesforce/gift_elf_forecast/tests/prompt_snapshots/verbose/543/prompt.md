# Task 543

A rolling task whose history has the five missing hours of the blackout.

`salesforce/gift-elf-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: elf
```

<!-- signal: load, 31471200-33314400 s, 512 values -->
![load](signal-1-load.svg)

```text
    Channel load: National electricity load, unit MWh, 0.000277778 Hz, 31471200-33314400 s.
```

```text
Forecast the next 16 values of the hourly national electricity load of Panama.
```

## Target

```text
33314400-33372000 s
```
