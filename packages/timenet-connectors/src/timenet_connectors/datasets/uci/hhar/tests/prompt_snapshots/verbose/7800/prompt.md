# Task 7800

A Nexus 4 at the waist in the test split while the person walks upstairs.

`uci/hhar@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  placement: waist, in a tight pouch
  Source: LG Nexus 4
```

<!-- signal: accelerometer_x, 1144.539685-1150.536994 s, 1192 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: Acceleration, unit m/s², 1144.539685-1150.536994 s.
      description: Acceleration including gravity along the x axis, which points to the right side of the device.
```

<!-- signal: accelerometer_y, 1144.539685-1150.536994 s, 1192 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: Acceleration, unit m/s², 1144.539685-1150.536994 s.
      description: Acceleration including gravity along the y axis, which points to the top of the device.
```

<!-- signal: accelerometer_z, 1144.539685-1150.536994 s, 1192 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: Acceleration, unit m/s², 1144.539685-1150.536994 s.
      description: Acceleration including gravity along the z axis, which points out of the screen.
```

<!-- signal: gyroscope_x, 1144.540417-1150.537756 s, 1192 values -->
![gyroscope_x](signal-4-gyroscope_x.svg)

```text
    Channel gyroscope_x: Angular velocity, unit rad/s, 1144.540417-1150.537756 s.
      description: Angular velocity around the x axis, which points to the right side of the device.
```

<!-- signal: gyroscope_y, 1144.540417-1150.537756 s, 1192 values -->
![gyroscope_y](signal-5-gyroscope_y.svg)

```text
    Channel gyroscope_y: Angular velocity, unit rad/s, 1144.540417-1150.537756 s.
      description: Angular velocity around the y axis, which points to the top of the device.
```

<!-- signal: gyroscope_z, 1144.540417-1150.537756 s, 1192 values -->
![gyroscope_z](signal-6-gyroscope_z.svg)

```text
    Channel gyroscope_z: Angular velocity, unit rad/s, 1144.540417-1150.537756 s.
      description: Angular velocity around the z axis, which points out of the screen.
```

```text
Which activity is the person doing?
Label set: activity
Options:
  - biking
  - sitting
  - standing
  - walking
  - walking upstairs
  - walking downstairs
Answer with one label (biking, walking, ...).
```

## Target

```text
walking upstairs
```
