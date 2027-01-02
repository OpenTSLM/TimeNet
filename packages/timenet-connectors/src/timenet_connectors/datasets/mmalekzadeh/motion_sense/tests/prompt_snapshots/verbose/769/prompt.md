# Task 769

Upstairs, test split. The turns of the staircase show as slow rotation around the vertical, on top of the steps.

`mmalekzadeh/motion-sense@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  placement: front trouser pocket
  Source: iPhone 6s
```

<!-- signal: attitude_pitch, 6-12 s, 300 values -->
![attitude_pitch](signal-1-attitude_pitch.svg)

```text
    Channel attitude_pitch: Attitude, unit rad, 50 Hz, 6-12 s.
      description: Pitch of the phone: its rotation around its short axis (the x axis). 0 means that the long axis is horizontal
```

<!-- signal: attitude_roll, 6-12 s, 300 values -->
![attitude_roll](signal-2-attitude_roll.svg)

```text
    Channel attitude_roll: Attitude, unit rad, 50 Hz, 6-12 s.
      description: Roll of the phone: its rotation around its long axis (the y axis)
```

<!-- signal: attitude_yaw, 6-12 s, 300 values -->
![attitude_yaw](signal-3-attitude_yaw.svg)

```text
    Channel attitude_yaw: Attitude, unit rad, 50 Hz, 6-12 s.
      description: Yaw of the phone: its rotation around the vertical. The study does not say which direction is 0
```

<!-- signal: gravity_x, 6-12 s, 300 values -->
![gravity_x](signal-4-gravity_x.svg)

```text
    Channel gravity_x: Gravity, unit g, 50 Hz, 6-12 s.
      description: Part of gravity along the x axis of the phone, which points to the right edge of the screen. Gravity points down, so the value is 1 g when this axis points to the ground
```

<!-- signal: gravity_y, 6-12 s, 300 values -->
![gravity_y](signal-5-gravity_y.svg)

```text
    Channel gravity_y: Gravity, unit g, 50 Hz, 6-12 s.
      description: Part of gravity along the y axis of the phone, which points to the top edge of the screen. Gravity points down, so the value is 1 g when this axis points to the ground
```

<!-- signal: gravity_z, 6-12 s, 300 values -->
![gravity_z](signal-6-gravity_z.svg)

```text
    Channel gravity_z: Gravity, unit g, 50 Hz, 6-12 s.
      description: Part of gravity along the z axis of the phone, which points out of the screen. Gravity points down, so the value is 1 g when this axis points to the ground
```

<!-- signal: gyroscope_x, 6-12 s, 300 values -->
![gyroscope_x](signal-7-gyroscope_x.svg)

```text
    Channel gyroscope_x: Angular velocity, unit rad/s, 50 Hz, 6-12 s.
      description: Angular velocity around the x axis of the phone, which points to the right edge of the screen. Positive values follow the right-hand rule. The bias of the gyroscope is removed
```

<!-- signal: gyroscope_y, 6-12 s, 300 values -->
![gyroscope_y](signal-8-gyroscope_y.svg)

```text
    Channel gyroscope_y: Angular velocity, unit rad/s, 50 Hz, 6-12 s.
      description: Angular velocity around the y axis of the phone, which points to the top edge of the screen. Positive values follow the right-hand rule. The bias of the gyroscope is removed
```

<!-- signal: gyroscope_z, 6-12 s, 300 values -->
![gyroscope_z](signal-9-gyroscope_z.svg)

```text
    Channel gyroscope_z: Angular velocity, unit rad/s, 50 Hz, 6-12 s.
      description: Angular velocity around the z axis of the phone, which points out of the screen. Positive values follow the right-hand rule. The bias of the gyroscope is removed
```

<!-- signal: linear_acceleration_x, 6-12 s, 300 values -->
![linear_acceleration_x](signal-10-linear_acceleration_x.svg)

```text
    Channel linear_acceleration_x: Acceleration without gravity, unit g, 50 Hz, 6-12 s.
      description: Acceleration without gravity along the x axis of the phone, which points to the right edge of the screen. The sign is opposite to the motion: a phone that speeds up along this axis has a negative value
```

<!-- signal: linear_acceleration_y, 6-12 s, 300 values -->
![linear_acceleration_y](signal-11-linear_acceleration_y.svg)

```text
    Channel linear_acceleration_y: Acceleration without gravity, unit g, 50 Hz, 6-12 s.
      description: Acceleration without gravity along the y axis of the phone, which points to the top edge of the screen. The sign is opposite to the motion: a phone that speeds up along this axis has a negative value
```

<!-- signal: linear_acceleration_z, 6-12 s, 300 values -->
![linear_acceleration_z](signal-12-linear_acceleration_z.svg)

```text
    Channel linear_acceleration_z: Acceleration without gravity, unit g, 50 Hz, 6-12 s.
      description: Acceleration without gravity along the z axis of the phone, which points out of the screen. The sign is opposite to the motion: a phone that speeds up along this axis has a negative value
```

```text
Which activity is the person doing?
Label set: activity
Options:
  - walking downstairs
  - walking upstairs
  - walking
  - jogging
  - sitting
  - standing
Answer with one label (walking downstairs, walking, ...).
```

## Target

```text
walking upstairs
```
