# Task 216

A history without missing hours.

`uci/seoul-bike-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 1843200 s window.
Record 1:
  Source: public bike system
```

<!-- signal: rented_bikes, 11520000-13363200 s, 512 values -->
![rented_bikes](signal-1-rented_bikes.svg)

```text
    Channel rented_bikes: Rented bikes, 0.000277778 Hz, 11520000-13363200 s.
```

```text
Forecast the next 16 values of the number of public bikes rented per hour in Seoul.
```

## Target

```text
13363200-13420800 s
```
