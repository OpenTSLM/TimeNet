# Task 12419

A task from another recording.

`uci/metropt-3-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 5075.543552 s window.
Record 1:
  Source: air compressor
```

<!-- signal: motor_current, 57912.744982-62988.288534 s, 512 values -->
![motor_current](signal-1-motor_current.svg)

```text
    Channel motor_current: Compressor motor current, unit A, 0.100876 Hz, 57912.744982-62988.288534 s.
```

```text
Forecast the next 16 values of the current in one phase of the motor of an air compressor on a metro train, read about every 10 seconds.
```

## Target

```text
62988.288534-63146.89927 s
```
