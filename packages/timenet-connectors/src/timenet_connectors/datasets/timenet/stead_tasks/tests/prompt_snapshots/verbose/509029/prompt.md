# Task 509029

The P arrival in a 14 s window that starts at 2.77 s. The reply counts from the start of the recording, as the prompt asks.

`timenet/stead-tasks@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 14 s window.
Record 1:
  Source: Seismic station
```

<!-- signal: E, 2.77-16.77 s, 1400 values -->
![E](signal-1-E.svg)

```text
    Channel E: Ground motion, unit count, 100 Hz, 2.77-16.77 s.
```

<!-- signal: N, 2.77-16.77 s, 1400 values -->
![N](signal-2-N.svg)

```text
    Channel N: Ground motion, unit count, 100 Hz, 2.77-16.77 s.
```

<!-- signal: Z, 2.77-16.77 s, 1400 values -->
![Z](signal-3-Z.svg)

```text
    Channel Z: Ground motion, unit count, 100 Hz, 2.77-16.77 s.
```

```text
When does the P wave arrive? Count the time from the start of the recording, not of the window.
Answer with the time of each event, one per line, such as "1-2 s" or "at 5 s". If an event is only on some channels, name them first, such as "<channel>: 1-2 s". If there are none, answer "No events".
```

## Target

```text
at 5 s
```
