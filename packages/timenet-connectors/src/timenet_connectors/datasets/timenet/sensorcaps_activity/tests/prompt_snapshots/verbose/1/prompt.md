# Task 1

Standing in HHAR. The axes remain nearly steady throughout the window.

`timenet/sensorcaps-activity@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: IMU
```

<!-- signal: accelerometer_x, 0-5.950001 s, 60 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: Accelerometer, 0-5.950001 s.
```

<!-- signal: accelerometer_y, 0-5.950001 s, 60 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: Accelerometer, 0-5.950001 s.
```

<!-- signal: accelerometer_z, 0-5.950001 s, 60 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: Accelerometer, 0-5.950001 s.
```

<!-- signal: gyroscope_x, 0-5.950001 s, 60 values -->
![gyroscope_x](signal-4-gyroscope_x.svg)

```text
    Channel gyroscope_x: Gyroscope, 0-5.950001 s.
```

<!-- signal: gyroscope_y, 0-5.950001 s, 60 values -->
![gyroscope_y](signal-5-gyroscope_y.svg)

```text
    Channel gyroscope_y: Gyroscope, 0-5.950001 s.
```

<!-- signal: gyroscope_z, 0-5.950001 s, 60 values -->
![gyroscope_z](signal-6-gyroscope_z.svg)

```text
    Channel gyroscope_z: Gyroscope, 0-5.950001 s.
```

```text
Which activity is the person performing?
Options:
  - biking
  - climbing stairs
  - descending stairs
  - jogging
  - lying
  - sitting
  - standing
  - walking
Answer with one label (climbing stairs, descending stairs, ...).
```

## Target

```text
standing
```
