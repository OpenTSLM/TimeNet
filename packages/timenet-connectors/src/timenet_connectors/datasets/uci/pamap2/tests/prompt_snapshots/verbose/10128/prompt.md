# Task 10128

Running, seen by the hand unit of the same person. 52 of its 600 rows are missing, and the ±6 g accelerometer reaches its limit.

`uci/pamap2@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 6 s window.
Record 1:
  placement: over the wrist of the dominant arm
  Source: Motion unit: hand
```

<!-- signal: accelerometer_16g_x, 3331.38-3337.38 s, 600 values -->
![accelerometer_16g_x](signal-1-accelerometer_16g_x.svg)

```text
    Channel accelerometer_16g_x: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the x axis of the motion unit, including gravity, from the sensor with a range of ±16 g
```

<!-- signal: accelerometer_16g_y, 3331.38-3337.38 s, 600 values -->
![accelerometer_16g_y](signal-2-accelerometer_16g_y.svg)

```text
    Channel accelerometer_16g_y: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the y axis of the motion unit, including gravity, from the sensor with a range of ±16 g
```

<!-- signal: accelerometer_16g_z, 3331.38-3337.38 s, 600 values -->
![accelerometer_16g_z](signal-3-accelerometer_16g_z.svg)

```text
    Channel accelerometer_16g_z: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the z axis of the motion unit, including gravity, from the sensor with a range of ±16 g
```

<!-- signal: accelerometer_6g_x, 3331.38-3337.38 s, 600 values -->
![accelerometer_6g_x](signal-4-accelerometer_6g_x.svg)

```text
    Channel accelerometer_6g_x: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the x axis of the motion unit, including gravity, from the sensor with a range of ±6 g. It cuts off stronger impacts
```

<!-- signal: accelerometer_6g_y, 3331.38-3337.38 s, 600 values -->
![accelerometer_6g_y](signal-5-accelerometer_6g_y.svg)

```text
    Channel accelerometer_6g_y: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the y axis of the motion unit, including gravity, from the sensor with a range of ±6 g. It cuts off stronger impacts
```

<!-- signal: accelerometer_6g_z, 3331.38-3337.38 s, 600 values -->
![accelerometer_6g_z](signal-6-accelerometer_6g_z.svg)

```text
    Channel accelerometer_6g_z: Acceleration, unit m/s², 100 Hz, 3331.38-3337.38 s.
      description: Acceleration along the z axis of the motion unit, including gravity, from the sensor with a range of ±6 g. It cuts off stronger impacts
```

<!-- signal: gyroscope_x, 3331.38-3337.38 s, 600 values -->
![gyroscope_x](signal-7-gyroscope_x.svg)

```text
    Channel gyroscope_x: Angular velocity, unit rad/s, 100 Hz, 3331.38-3337.38 s.
      description: Angular velocity around the x axis of the motion unit
```

<!-- signal: gyroscope_y, 3331.38-3337.38 s, 600 values -->
![gyroscope_y](signal-8-gyroscope_y.svg)

```text
    Channel gyroscope_y: Angular velocity, unit rad/s, 100 Hz, 3331.38-3337.38 s.
      description: Angular velocity around the y axis of the motion unit
```

<!-- signal: gyroscope_z, 3331.38-3337.38 s, 600 values -->
![gyroscope_z](signal-9-gyroscope_z.svg)

```text
    Channel gyroscope_z: Angular velocity, unit rad/s, 100 Hz, 3331.38-3337.38 s.
      description: Angular velocity around the z axis of the motion unit
```

<!-- signal: magnetometer_x, 3331.38-3337.38 s, 600 values -->
![magnetometer_x](signal-10-magnetometer_x.svg)

```text
    Channel magnetometer_x: Magnetic field, unit µT, 100 Hz, 3331.38-3337.38 s.
      description: Magnetic field along the x axis of the motion unit
```

<!-- signal: magnetometer_y, 3331.38-3337.38 s, 600 values -->
![magnetometer_y](signal-11-magnetometer_y.svg)

```text
    Channel magnetometer_y: Magnetic field, unit µT, 100 Hz, 3331.38-3337.38 s.
      description: Magnetic field along the y axis of the motion unit
```

<!-- signal: magnetometer_z, 3331.38-3337.38 s, 600 values -->
![magnetometer_z](signal-12-magnetometer_z.svg)

```text
    Channel magnetometer_z: Magnetic field, unit µT, 100 Hz, 3331.38-3337.38 s.
      description: Magnetic field along the z axis of the motion unit
```

```text
Which activity is the person doing?
Label set: activity
Options:
  - lying: Lying quietly. Small movements, such as a change of posture, are allowed.
  - sitting: Sitting in a chair in any comfortable posture.
  - standing: Standing still, or standing still and talking, possibly with gestures.
  - walking: Walking outside at a moderate to brisk pace of 4 to 6 km/h.
  - running: Jogging outside at a speed that suits the person.
  - cycling: Riding a real bike outside at a slow to moderate pace.
  - Nordic walking: Walking with poles, outside on asphalt.
  - watching TV: Watching TV at home, lying or sitting.
  - computer work: Working normally in the office.
  - car driving: Driving between the office and home.
  - ascending stairs: Going up five floors in a building.
  - descending stairs: Going down five floors in a building.
  - vacuum cleaning: Vacuum cleaning one or two office rooms, which includes moving objects such as chairs.
  - ironing: Ironing one or two shirts or T-shirts.
  - folding laundry: Folding shirts, T-shirts or bed linen.
  - house cleaning: Dusting shelves, which includes taking books and other things off and putting them back.
  - playing soccer: Playing one against one or two against one: running with the ball, dribbling, passing and shooting.
  - rope jumping: Jumping rope, with both feet at the same time or with alternate feet.
Answer with one label (watching TV, computer work, ...).
```

## Target

```text
running
```
