# PAMAP2 Physical Activity Monitoring

PAMAP2 is a study of everyday, household and sport activities. Nine people wore three motion units
and a heart rate monitor. This connector reads the [release of the UCI Machine Learning
Repository](https://doi.org/10.24432/C5NW2H).

The release has 14 text files with one row for every 10 ms. Each person has a file for the protocol,
which is a fixed list of twelve activities. Five of them also have a file with optional activities.
In total there are 10.7 hours, of which 7.6 hours have an activity label.

## Records

Each file becomes four Records on one shared time origin, 56 in total. The times are the time stamps
of the file, which start at 5 to 16 seconds and not at 0.

- **One Record for each motion unit**, a Colibri wireless inertial measurement unit. The `placement`
  annotation says where the person wore it: over the wrist of the dominant arm, on the chest, or on
  the ankle of the dominant side. The 13 Signals have 100 values per second:

  | Signals | Unit | Content |
  | --- | --- | --- |
  | `accelerometer_16g_x`, `_y`, `_z` | m/s² | Acceleration, including gravity, in a range of ±16 g |
  | `accelerometer_6g_x`, `_y`, `_z` | m/s² | The same from a second sensor, in a range of ±6 g |
  | `gyroscope_x`, `_y`, `_z` | rad/s | Angular velocity |
  | `magnetometer_x`, `_y`, `_z` | µT | Magnetic field |
  | `temperature` | °C | Temperature that the motion unit measures |

- **One Record for the heart rate monitor.** Its Signal has the time of each of the readings, about
  nine per second. The file writes `NaN` in the rows between two readings. These are not missing
  values, so the Signal leaves them out.

Annotations describe the person: `subject_ids`, `sex`, `age`, `height`, `weight`,
`resting_heart_rate`, `max_heart_rate` and `dominant_hand`. `session` is `protocol` or `optional`.
Each `activity` interval is a stretch with one label. The time between activities has label 0 in the
source. It stays unlabelled, because the study says that nobody should analyse it.

The study recommends the ±16 g accelerometer. The ±6 g one is not precisely calibrated with it, and
strong impacts exceed its range. Its values also come 10 ms (one row) later than those of the ±16 g
one.

The study calls the four orientation columns of each unit invalid, so the connector leaves them out.

### Directions of the axes

The release does not document how the axes of a unit lie on the body. The readings show it. An
accelerometer at rest measures 9.8 m/s² on the axis that points up. These are the medians of the ±16
g accelerometer while standing, over the eight people who stood:

| Motion unit | x | y | z | Direction |
| --- | ---: | ---: | ---: | --- |
| Hand | -9.2 to -7.6 | -2.1 to 5.3 | 0.4 to 4.5 | x points down, along the hanging arm |
| Chest | -0.2 to 1.0 | 9.1 to 9.7 | -4.2 to 1.1 | y points up |
| Ankle | 9.0 to 9.8 | -2.3 to 1.1 | -3.4 to -0.9 | x points up, along the lower leg |

While lying, the z axis of the chest unit points up, so it points forward from the chest.
Participant 108 is left-handed and wore the hand and ankle units on the left side. There, the y axes
of these two units point to the other side of the body.

## Tasks

13,440 classification tasks ask "Which activity is the person doing?". Each task shows 6 seconds of
the four motion sensors of one unit, without the temperature. The windows are cut from the start of
each labelled stretch without overlap, and the rest of a stretch gets no task. Each of the 4,480
windows gives one task for each of the three units.

## Split

The release has no official split. The connector splits by person. The people are fixed in
`participants.py`, because no person did every activity:

- **Test:** 106 and 109. Together they did 16 of the 18 activities. Participant 109 did only rope
  jumping in the protocol.
- **Validation:** 102, who did all activities of the protocol and none of the optional ones.
- **Training:** 101, 103, 104, 105, 107 and 108. Only participant 101 watched TV and drove a car, so
  these two activities are only here. Only participants 108 and 109 played soccer, so the training
  and the test split have one each.

Tasks for each activity:

| Activity | Train | Validation | Test |
| --- | ---: | ---: | ---: |
| lying | 720 | 117 | 114 |
| sitting | 690 | 111 | 114 |
| standing | 690 | 126 | 120 |
| walking | 897 | 162 | 126 |
| running | 327 | 45 | 114 |
| cycling | 585 | 123 | 102 |
| Nordic walking | 648 | 147 | 132 |
| watching TV | 417 | 0 | 0 |
| computer work | 894 | 0 | 648 |
| car driving | 270 | 0 | 0 |
| ascending stairs | 417 | 84 | 63 |
| descending stairs | 375 | 72 | 54 |
| vacuum cleaning | 657 | 102 | 105 |
| ironing | 852 | 144 | 186 |
| folding laundry | 252 | 0 | 243 |
| house cleaning | 618 | 0 | 312 |
| playing soccer | 87 | 0 | 141 |
| rope jumping | 141 | 66 | 30 |
| **All** | **9,537** | **1,299** | **2,604** |

`opentslm/har-cot` and `bash-lab/sensorcaps` hold windows of the same recordings, together with other
datasets, and do not say which person a window is from. Their training splits can therefore contain
people of the test split here.

## What gives the answer away

- **The time of a window.** The protocol had a fixed order of twelve activities. Five people did all
  of them. The recordings of 104 and 107 have eleven, that of 103 has eight, and that of 109 has only
  rope jumping. The order was nearly the same for all, so the time since the start of the recording gives
  much of the answer. A classifier that sees only the start time of
  the window is right in 80% of the protocol windows of test participant 106. Do not show this time
  to a model. `VerbosePromptRenderer` writes it, and `BasicPromptRenderer` does not.
- **Missing readings.** The wireless link lost more readings in some activities. 79% of the walking
  windows have a missing reading, but only 5% of the lying windows.

## Known problems in the source

The connector keeps these values as they are.

- **Missing readings.** 3,774 of the 13,440 windows have at least one row in which the unit has no
  reading: 1,144 for the hand, 791 for the chest and 1,839 for the ankle. These rows are nulls. The
  longest gap is 0.77 seconds, so no window is without readings of a sensor.
- **Joined recordings.** If a recording was stopped, the study put its parts together in the
  unlabelled time, but kept the time stamps continuous. The files do not mark these places. At six
  places, the temperature of all three units jumps between two rows. Time differences across these
  places are too short. No labelled stretch contains one.

  | File | First row of the next part | Time stamp | Temperature of the chest unit |
  | --- | ---: | ---: | --- |
  | `Optional/subject108.dat` | 158,457 | 1,590.43 s | 36.6 to 33.8 °C |
  | `Optional/subject109.dat` | 157,088 | 1,576.98 s | 37.1 to 31.8 °C |
  | `Protocol/subject102.dat` | 400,219 | 4,007.82 s | 32.1 to 30.9 °C |
  | `Protocol/subject103.dat` | 160,022 | 1,605.85 s | 36.9 to 35.9 °C |
  | `Protocol/subject104.dat` | 143,992 | 1,445.62 s | 36.0 to 34.8 °C |
  | `Protocol/subject108.dat` | 269,058 | 2,696.46 s | 36.9 to 35.1 °C |

- **Very short stretches.** Participant 104 has one row of running, the last row of the file, and
  participant 106 has 2.56 seconds of rope jumping. `PerformedActivitiesSummary.pdf` agrees. Both
  have an `activity` interval but no task.
- **Accelerometer limits.** The ±6 g accelerometer reaches its limit (at least 60 m/s²) in 826
  windows, 538 of them on the ankle, for example in the 6 seconds from row 249,022 of
  `Optional/subject101.dat`. The ±16 g one reaches its limit (at least 153 m/s²) in 133 windows, 119
  of them on the ankle.
- **Magnetometer scale.** The magnetic field that participant 101 measured while walking is 64 to 67
  µT in all three units, and 36 to 54 µT for the other people. The magnetometers were probably
  calibrated differently for this person.
- **Magnetic objects.** The hand unit measured more than 150 µT in 2,138 rows of
  `Protocol/subject105.dat`, from row 87,647, while the person stood and ironed. The field of the
  earth is about 48 µT.
- **Heart rate jumps.** The heart rate changes by 10 or more between two readings at ten places,
  five of them inside a labelled stretch, for example from 111 to 77 in row 9,370 of
  `Protocol/subject104.dat` while lying.
