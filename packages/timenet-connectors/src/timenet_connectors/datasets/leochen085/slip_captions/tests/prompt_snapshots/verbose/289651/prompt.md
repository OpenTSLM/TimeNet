# Task 289651

Three Capture24 axes are shown at 30 Hz. The question is about the Y axis only.

`leochen085/slip-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Capture24
```

<!-- signal: X-axis acceleration, 0-60 s, 1800 values -->
![X-axis acceleration](signal-1.svg)

```text
    Channel X-axis acceleration: Accelerometer, 30 Hz, 0-60 s.
```

<!-- signal: Y-axis acceleration, 0-60 s, 1800 values -->
![Y-axis acceleration](signal-2.svg)

```text
    Channel Y-axis acceleration: Accelerometer, 30 Hz, 0-60 s.
```

<!-- signal: Z-axis acceleration, 0-60 s, 1800 values -->
![Z-axis acceleration](signal-3.svg)

```text
    Channel Z-axis acceleration: Accelerometer, 30 Hz, 0-60 s.
```

```text
The channels in order are X-axis acceleration, Y-axis acceleration, Z-axis acceleration. Answer the questions about each channel below. Sample positions start at zero.
Y-axis acceleration: Estimate the mean, population standard deviation, minimum and maximum. Report each to two decimal places. Give one sample position for the minimum and one for the maximum.
```

## Target

```text
Y-axis acceleration: The mean is -0.60 and the standard deviation is 0.34. The minimum is -3.03 at sample 977 and the maximum is 2.12 at sample 975.
```
