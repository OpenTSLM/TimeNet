# Task 664

The motor current of a working compressor.

`uci/metropt-3-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 5075.18976 s window.
Record 1:
  Source: air compressor
```

<!-- signal: motor_current, 26159.03472-31234.22448 s, 512 values -->
![motor_current](signal-1-motor_current.svg)

```text
    Channel motor_current: Compressor motor current, unit A, 0.100883 Hz, 26159.03472-31234.22448 s.
```

```text
Forecast the next 16 values of the current in one phase of the motor of an air compressor on a metro train, read about every 10 seconds.
```

## Target

```text
31234.22448-31392.82416 s
```
