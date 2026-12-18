# bash-lab/opensqa@1.1.0 · Task 92151 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: hhar IMU
```

<!-- signal: accelerometer_x, 0-6 s, 60 values -->
![accelerometer_x](signal-1-accelerometer_x.svg)

```text
    Channel accelerometer_x: OpenSQA accelerometer axis, 10 Hz, 0-6 s.
```

<!-- signal: accelerometer_y, 0-6 s, 60 values -->
![accelerometer_y](signal-2-accelerometer_y.svg)

```text
    Channel accelerometer_y: OpenSQA accelerometer axis, 10 Hz, 0-6 s.
```

<!-- signal: accelerometer_z, 0-6 s, 60 values -->
![accelerometer_z](signal-3-accelerometer_z.svg)

```text
    Channel accelerometer_z: OpenSQA accelerometer axis, 10 Hz, 0-6 s.
```

<!-- signal: gyroscope_x, 0-6 s, 60 values -->
![gyroscope_x](signal-4-gyroscope_x.svg)

```text
    Channel gyroscope_x: OpenSQA gyroscope axis, 10 Hz, 0-6 s.
```

<!-- signal: gyroscope_y, 0-6 s, 60 values -->
![gyroscope_y](signal-5-gyroscope_y.svg)

```text
    Channel gyroscope_y: OpenSQA gyroscope axis, 10 Hz, 0-6 s.
```

<!-- signal: gyroscope_z, 0-6 s, 60 values -->
![gyroscope_z](signal-6-gyroscope_z.svg)

```text
    Channel gyroscope_z: OpenSQA gyroscope axis, 10 Hz, 0-6 s.
```

```text
How can you differentiate between walking on different types of surfaces (e.g., concrete, grass) based on the provided sensor data?
```

## Target

```text
The impact forces recorded in the accelerometer data during each step can vary based on the surface type. A harder surface like concrete would result in sharper and higher peaks in the accelerometer data compared to a softer surface like grass, where the peaks would be more gradual.
```
