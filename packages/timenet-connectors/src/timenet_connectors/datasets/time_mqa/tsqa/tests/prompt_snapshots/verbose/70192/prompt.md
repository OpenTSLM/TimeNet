# Task 70192

Ten phone readings per axis at 20 Hz. The six activity labels follow the question order.

`time-mqa/tsqa@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Accelerometer
```

<!-- signal: accelerometer_x, 0-0.5 s, 10 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: Accelerometer, unit m/s², 20 Hz, 0-0.5 s.
```

<!-- signal: accelerometer_y, 0-0.5 s, 10 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: Accelerometer, unit m/s², 20 Hz, 0-0.5 s.
```

<!-- signal: accelerometer_z, 0-0.5 s, 10 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: Accelerometer, unit m/s², 20 Hz, 0-0.5 s.
```

```text
Following data provides accelerometer data for activity recognition research. The dataset has a sampling rate of 20Hz and records accelerometer data for six activity states: walking, jogging, sitting, standing, upstairs, and downstairs. Each sample includes acceleration values for the X, Y, and Z axes, ranging from -20 to 20, where 10 represents 1g and 0 indicates no acceleration. The recorded acceleration includes gravitational acceleration, so when the phone is stationary on a flat surface, the vertical axis registers approximately ±10. We provide 10 timestamps of accelerometer data, with each timestamp containing X, Y, and Z values, for a total of 30 values. The recorded Time Serie is <series 1>. Please judge whether this data corresponds to 'Walking' or 'Jogging' or 'Upstairs' or 'Downstairs' or 'Sitting' or 'Standing' given information above.
Label set: activity
Options:
  - Walking
  - Jogging
  - Upstairs: Walking up stairs.
  - Downstairs: Walking down stairs.
  - Sitting
  - Standing
Answer with one label (Walking, Downstairs, ...).
```

## Target

```text
Walking
```
