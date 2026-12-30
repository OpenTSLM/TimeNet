# MotionSense

MotionSense holds the motion of a phone in the front trouser pocket of 24 people who walked, jogged,
climbed stairs, sat and stood on a university campus. Malekzadeh et al. publish it on
[GitHub](https://github.com/mmalekzadeh/motion-sense). This connector reads the participant table and
the `A_DeviceMotion_data` archive at commit `261cb0d`.

Each person made 15 recordings, and each recording has one activity. The names of the source folders
hold the activity and the number of the trial, for example `dws_1` for walking downstairs.

## Records

Each of the 360 recordings becomes one Record, except for one that has a gap and becomes two. Together
they last 7.8 hours. A Record has these parts:

- 12 Signals at 50 Hz. Apple's Core Motion framework computed them from the accelerometer and the
  gyroscope of the phone. Values are unchanged, and none is missing.

  | Signals | Source columns | Unit |
  | --- | --- | --- |
  | `attitude_roll`, `attitude_pitch`, `attitude_yaw` | `attitude.*` | rad |
  | `gravity_x`, `_y`, `_z` | `gravity.*` | g |
  | `gyroscope_x`, `_y`, `_z` | `rotationRate.*` | rad/s |
  | `linear_acceleration_x`, `_y`, `_z` | `userAcceleration.*` | g |

- A `description` of each Signal. The units and the axes come from the
  [documentation of Core Motion](https://developer.apple.com/documentation/coremotion/cmmotionmanager).
  The x axis points to the right edge of the screen, the y axis to the top edge, and the z axis out of
  the screen. Gravity points down. The accelerometer reading is the sum of gravity and linear
  acceleration, so linear acceleration has the opposite sign of the real acceleration of the phone.
  For example, the push of the ground at each step gives a peak in the direction of gravity.
- `device`, `placement` and `activity` annotations.
- `subject_ids`, `sex`, `age`, `height` and `weight` annotations of the participant.

The metadata holds the name of the source file, such as `dws_1/sub_1`, and the number of its first row
in that file. The source has no timestamps. The times of a Record count from its first row, and the
time between two Records is unknown.

## Tasks

The 4,483 classification tasks ask "Which activity is the person doing?" about windows of 6 seconds.
Windows do not overlap and start at the beginning of a Record. The rest of a Record that does not fill
a window gets no task.

## Split

The split is by person. The test split has participants 5, 10, 12 and 22. The authors hold out these
two women and two men in their evaluation on unseen people. Their notebooks list them as 4, 9, 11 and
21, because they count from 0. The validation split has participants 7, 14 and 20, which were chosen by
hand from the other 20 people.

| Activity | Train | Validation | Test |
| --- | ---: | ---: | ---: |
| walking downstairs | 285 | 46 | 63 |
| walking upstairs | 344 | 61 | 77 |
| walking | 800 | 139 | 173 |
| jogging | 303 | 52 | 70 |
| sitting | 763 | 138 | 170 |
| standing | 726 | 118 | 155 |
| Total | 3,221 | 554 | 708 |

## Data fixes

- **Two stair recordings of participant 9 get no task (16 windows).** The labels of `dws_2/sub_9` and
  `ups_3/sub_9` are probably swapped. The staircases turn, and people turn left on the way down and
  right on the way up in all 142 other stair recordings. In these two recordings it is the other way
  round. The gait shows the same without the turns: a classifier that learned from the other stair
  recordings of the same person gives the source label a probability of 0.10 and 0.06, the two
  lowest values of all 144 stair recordings. The Records are kept. Their `activity` is the label of
  the source, and a `label_problem` annotation marks them.
- **A copied recording gets no task (34 windows).** `sit_5/sub_1` and `sit_13/sub_1` are the same file,
  also in the archives of the raw sensors. It lasts 206 seconds, and the other recordings of trial 13
  last at most 153, so the real recording of trial 13 is probably missing. Only `sit_5/sub_1` has
  tasks, so no window appears twice. The Record of `sit_13/sub_1` is kept, and a `recording_problem`
  annotation marks it.
- **A recording with a hidden gap is split into two Records.** The phone turns by 59 degrees between
  rows 2830 and 2831 of `jog_9/sub_19`, but its rotation rate allows only 1 degree. Rows are missing
  there, and the source does not say how many. The first Record ends with row 2830, and the second one
  starts with row 2831. Together they have all rows of the file.

## Known problems in the source

The connector keeps this content as it is.

- **Turns give away the stairs.** All people used the same staircases, so the direction of the turns
  alone separates upstairs from downstairs in 95% of the 6-second windows.
- **Late windows are rarely walking.** Recordings of sitting and standing are the longest. No window of
  the stairs or of jogging starts after 102 seconds. A prompt that states the time of the window
  therefore gives a hint. A rule that uses only the start time is right for 29% of the test tasks, and
  the most common activity is 24% of them.
- **Position of the phone.** People put the phone into the pocket in different ways. The top edge points
  down in most recordings, but up in four of them, for example in `std_14/sub_5`.
- **Short movements in still recordings.** The phone turns clearly in 6 windows of standing, for example
  between 42 and 48 seconds in `std_14/sub_15`.
- **Sensor limit.** The accelerometer stops at 8 g. 18 rows of jogging are within 0.1 g of the limit on
  one axis or beyond it, for example in `jog_9/sub_16`.
- **Phone model.** The paper names an iPhone 6s. The README of the source names both iPhone 6s and
  iPhone 6.

## Raw accelerometer and gyroscope

The source has two more archives with the raw readings of the accelerometer and the gyroscope. This
dataset leaves them out, because they share no clock with the 12 channels:

- The accelerometer files have 17 to 198 more rows. Their rows match gravity plus linear acceleration
  only if their rate is about 1.1% higher, with a different start for each recording. Such a fit places
  every window of 359 recordings within 0.02 seconds, but fails for `jog_9/sub_19`.
- The gyroscope files have up to 5 more rows. They match the rotation rate plus a constant, but the
  offset between the rows changes within many recordings.

They would add little, because the 12 channels were computed from the same readings.

## Related datasets

`bash-lab/sensorcaps` and `bash-lab/opensqa` hold windows of the same recordings without participant
numbers. All of their tasks are for training, so they overlap with the test split of this dataset.
