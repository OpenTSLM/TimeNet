# Task 8739

Sitting in the test split, from the phone on the belt. The phone hardly moves, and its magnetometer shows a field that metal nearby disturbs.

`utwente/shoaib@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  placement: belt clip towards the right leg, phone in landscape orientation
  Source: Phone
```

<!-- signal: accelerometer_x, 12-18 s, 300 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: Acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone, including gravity, along its x axis, which points to the right of the screen.
```

<!-- signal: accelerometer_y, 12-18 s, 300 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: Acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone, including gravity, along its y axis, which points to the top of the screen.
```

<!-- signal: accelerometer_z, 12-18 s, 300 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: Acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone, including gravity, along its z axis, which points out of the screen.
```

<!-- signal: gyroscope_x, 12-18 s, 300 values -->
![gyroscope_x](signal-4-gyroscope_x.svg)

```text
    Channel gyroscope_x: Angular velocity, unit rad/s, 50 Hz, 12-18 s.
      description: Rotation rate of the phone around its x axis, which points to the right of the screen.
```

<!-- signal: gyroscope_y, 12-18 s, 300 values -->
![gyroscope_y](signal-5-gyroscope_y.svg)

```text
    Channel gyroscope_y: Angular velocity, unit rad/s, 50 Hz, 12-18 s.
      description: Rotation rate of the phone around its y axis, which points to the top of the screen.
```

<!-- signal: gyroscope_z, 12-18 s, 300 values -->
![gyroscope_z](signal-6-gyroscope_z.svg)

```text
    Channel gyroscope_z: Angular velocity, unit rad/s, 50 Hz, 12-18 s.
      description: Rotation rate of the phone around its z axis, which points out of the screen.
```

<!-- signal: linear_acceleration_x, 12-18 s, 300 values -->
![linear_acceleration_x](signal-7-linear_acceleration_x.svg)

```text
    Channel linear_acceleration_x: Linear acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone without gravity, as the phone estimated it, along its x axis, which points to the right of the screen.
```

<!-- signal: linear_acceleration_y, 12-18 s, 300 values -->
![linear_acceleration_y](signal-8-linear_acceleration_y.svg)

```text
    Channel linear_acceleration_y: Linear acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone without gravity, as the phone estimated it, along its y axis, which points to the top of the screen.
```

<!-- signal: linear_acceleration_z, 12-18 s, 300 values -->
![linear_acceleration_z](signal-9-linear_acceleration_z.svg)

```text
    Channel linear_acceleration_z: Linear acceleration, unit m/s², 50 Hz, 12-18 s.
      description: Acceleration of the phone without gravity, as the phone estimated it, along its z axis, which points out of the screen.
```

<!-- signal: magnetometer_x, 12-18 s, 300 values -->
![magnetometer_x](signal-10-magnetometer_x.svg)

```text
    Channel magnetometer_x: Magnetic field, unit µT, 50 Hz, 12-18 s.
      description: Magnetic field at the phone along its x axis, which points to the right of the screen.
```

<!-- signal: magnetometer_y, 12-18 s, 300 values -->
![magnetometer_y](signal-11-magnetometer_y.svg)

```text
    Channel magnetometer_y: Magnetic field, unit µT, 50 Hz, 12-18 s.
      description: Magnetic field at the phone along its y axis, which points to the top of the screen.
```

<!-- signal: magnetometer_z, 12-18 s, 300 values -->
![magnetometer_z](signal-12-magnetometer_z.svg)

```text
    Channel magnetometer_z: Magnetic field, unit µT, 50 Hz, 12-18 s.
      description: Magnetic field at the phone along its z axis, which points out of the screen.
```

```text
Which activity is the person doing?
Label set: activity: The activity of a person who wears a phone.
Options:
  - walking
  - standing
  - jogging
  - sitting
  - biking
  - walking upstairs
  - walking downstairs
Answer with one label (sitting, walking upstairs, ...).
```

## Target

```text
sitting
```
