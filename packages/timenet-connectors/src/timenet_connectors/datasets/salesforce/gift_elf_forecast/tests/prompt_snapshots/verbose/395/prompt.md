# Task 395

A typical rolling task: the next 16 hours after a history of 512 hours.

`salesforce/gift-elf-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: elf
```

<!-- signal: load, 22352400-24195600 s, 512 values -->
![load](signal-1-load.svg)

```text
    Channel load: National electricity load, unit MWh, 0.000277778 Hz, 22352400-24195600 s.
```

```text
Forecast the next 16 values of the hourly national electricity load of Panama.
```

## Target

```text
24195600-24253200 s
```
