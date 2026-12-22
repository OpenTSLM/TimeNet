# Task 58892

One reading per axis from the ankle, thigh and hip sensors. The task asks whether gait froze.

`time-mqa/tsqa@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Accelerometer
```

<!-- signal: ankle_forward, 0-0.015625 s, 1 values -->
![ankle_forward](signal-1-ankle_forward.svg)

```text
    Channel ankle_forward: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: ankle_lateral, 0-0.015625 s, 1 values -->
![ankle_lateral](signal-2-ankle_lateral.svg)

```text
    Channel ankle_lateral: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: ankle_vertical, 0-0.015625 s, 1 values -->
![ankle_vertical](signal-3-ankle_vertical.svg)

```text
    Channel ankle_vertical: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: hip_forward, 0-0.015625 s, 1 values -->
![hip_forward](signal-4-hip_forward.svg)

```text
    Channel hip_forward: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: hip_lateral, 0-0.015625 s, 1 values -->
![hip_lateral](signal-5-hip_lateral.svg)

```text
    Channel hip_lateral: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: hip_vertical, 0-0.015625 s, 1 values -->
![hip_vertical](signal-6-hip_vertical.svg)

```text
    Channel hip_vertical: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: thigh_forward, 0-0.015625 s, 1 values -->
![thigh_forward](signal-7-thigh_forward.svg)

```text
    Channel thigh_forward: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: thigh_lateral, 0-0.015625 s, 1 values -->
![thigh_lateral](signal-8-thigh_lateral.svg)

```text
    Channel thigh_lateral: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

<!-- signal: thigh_vertical, 0-0.015625 s, 1 values -->
![thigh_vertical](signal-9-thigh_vertical.svg)

```text
    Channel thigh_vertical: Accelerometer, unit mg_0, 64 Hz, 0-0.015625 s.
```

```text
This dataset captures gait freezing using wearable accelerometers placed on the ankle (lower leg), thigh (above the knee), and hip, with 3D acceleration data recorded at 64 Hz. It includes nine measurements (following the order): horizontal forward, vertical, and horizontal lateral accelerations for the ankle (lower leg); horizontal forward, vertical, and horizontal lateral accelerations for the thigh; and horizontal forward, vertical, and horizontal lateral accelerations for the hip, all expressed in milligrams (mg). The input Time Serie is <series 1>. Please judge whether this data corresponds to No freeze or Freeze. given information above.
Label set: gait_freezing
Options:
  - No freeze
  - Freeze: Freezing of gait.
Answer with one label (No freeze, Freeze).
```

## Target

```text
Freeze
```
