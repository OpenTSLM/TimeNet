# Task 539

Lying, person 9 in the test split. Gravity is on the y and z axes. In this recording, the sign of y is the opposite of most others, because the phone was worn differently.

`uci/hapt@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  placement: waist
  Source: Phone
```

<!-- signal: accelerometer_x, 81.62-87.62 s, 300 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: Acceleration, unit g, 50 Hz, 81.62-87.62 s.
      description: Acceleration with gravity along the x axis of the phone, which points up while the person stands
```

<!-- signal: accelerometer_y, 81.62-87.62 s, 300 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: Acceleration, unit g, 50 Hz, 81.62-87.62 s.
      description: Acceleration with gravity along the y axis of the phone, which is roughly horizontal while the person stands
```

<!-- signal: accelerometer_z, 81.62-87.62 s, 300 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: Acceleration, unit g, 50 Hz, 81.62-87.62 s.
      description: Acceleration with gravity along the z axis of the phone, which is roughly horizontal while the person stands
```

<!-- signal: gyroscope_x, 81.62-87.62 s, 300 values -->
![gyroscope_x](signal-4-gyroscope_x.svg)

```text
    Channel gyroscope_x: Angular velocity, unit rad/s, 50 Hz, 81.62-87.62 s.
      description: Angular velocity around the x axis of the phone, which points up while the person stands
```

<!-- signal: gyroscope_y, 81.62-87.62 s, 300 values -->
![gyroscope_y](signal-5-gyroscope_y.svg)

```text
    Channel gyroscope_y: Angular velocity, unit rad/s, 50 Hz, 81.62-87.62 s.
      description: Angular velocity around the y axis of the phone, which is roughly horizontal while the person stands
```

<!-- signal: gyroscope_z, 81.62-87.62 s, 300 values -->
![gyroscope_z](signal-6-gyroscope_z.svg)

```text
    Channel gyroscope_z: Angular velocity, unit rad/s, 50 Hz, 81.62-87.62 s.
      description: Angular velocity around the z axis of the phone, which is roughly horizontal while the person stands
```

```text
Which activity is the person doing?
Label set: activity
Options:
  - walking
  - walking upstairs
  - walking downstairs
  - sitting
  - standing
  - lying
Answer with one label (walking, sitting, ...).
```

## Target

```text
lying
```
