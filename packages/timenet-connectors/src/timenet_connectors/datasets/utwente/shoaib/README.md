# Shoaib Activity Recognition

Ten people did seven activities while they wore five phones at the same time. Shoaib et al. from the
Pervasive Systems group of the University of Twente published the recordings with the paper
[Fusion of Smartphone Motion Sensors for Physical Activity Recognition](https://doi.org/10.3390/s140610146).
The connector reads the "Sensors activity dataset" from the
[dataset page](https://www.utwente.nl/en/eemcs/ps/research/dataset/) of the group. It is a RAR archive, which
the connector extracts with `unrar2-cffi`.

The release has no licence. The dataset page states:

> Pervasive Systems group has a number of data sets, source codes, and APPs, which with a proper
> acknowledgement, can be used for research purposes.

## Records

Each file of the release has the readings of one participant, with the five phones side by side. It holds
9,000 rows, which are 3 minutes, for each activity. Many of these stretches consist of several recordings, see
[Joints](#joints-between-recordings). Each recording of each phone becomes one Record. There are 720 Records
from 144 recordings, with these parts:

- 12 Signals at 50 Hz, which is the rate that the release documents. Values are unchanged, and no reading is
  missing.

  | Signals | Unit |
  | --- | --- |
  | `accelerometer_x`, `_y`, `_z`, including gravity | m/s² |
  | `linear_acceleration_x`, `_y`, `_z`, without gravity, as estimated by the phone | m/s² |
  | `gyroscope_x`, `_y`, `_z` | rad/s |
  | `magnetometer_x`, `_y`, `_z` | µT |

  The release does not state the units. They are the units of the Android sensor interface, and the data agrees
  with them. For all phones, acceleration minus linear acceleration has a median magnitude of 9.81 m/s². The
  gyroscope in rad/s explains how the direction of gravity turns between rows, at 50 rows per second. The
  directions of the axes in the descriptions are also those of Android.
- `placement` and `device` annotations: where the participant wore the phone, and its model.
- The `activity`, which is the same for the whole Record.
- `subject_ids`, `sex` and `age_band`. The release states only that all participants were men between 25 and 30.

The metadata holds the `file` and the `first_line` at which the recording starts. These two fields identify the
recording: the Records of its five phones have the same values. Rows with the same line number are only roughly
the same moment, because the phones are not in step. The table in
[Known problems](#known-problems-in-the-source) shows by how much.

Each Record therefore has its own time origin. The release also does not tell how much time is between the
recordings of a participant: its time stamps are rounded to `1.39E+12` in every row.

## Tasks

Each task asks which of the seven activities a person is doing in a window of 6 seconds from one phone. Windows
start at the beginning of each recording and do not overlap. The rest of a recording gets no task. The placement
of the phone and the descriptions of the Signals are part of the input.

## Split

The release has no split. This connector splits by participant: 7 for validation, 9 and 10 for testing, and
the other seven for training. Everybody did all activities, so every split has all of them. The participants are
fixed by hand in `connector.py`. Participant 8 is in the training split, because only this person wore the belt
phone the other way up.

| Activity | Train | Validation | Test |
| --- | ---: | ---: | ---: |
| walking | 1,045 | 150 | 300 |
| standing | 1,040 | 150 | 280 |
| jogging | 1,050 | 150 | 300 |
| sitting | 1,050 | 150 | 300 |
| biking | 1,020 | 150 | 300 |
| walking upstairs | 1,035 | 150 | 295 |
| walking downstairs | 980 | 150 | 290 |
| Total | 7,220 | 1,050 | 2,065 |

`opentslm/har-cot`, `bash-lab/sensorcaps` and `bash-lab/opensqa` hold windows of recordings by Shoaib et al.
Their splits can overlap with the split here.

## Joints between recordings

At 74 places inside the stretches, the readings of all five phones jump in the same row. The release does not
mention these joints. One example is line 48003 of `Participant_2.csv`, where walking upstairs continues with
another recording after one minute. Real movement cannot cause such a jump, because the phones are shifted
against each other (see below), so they show a real event in different rows.

The connector starts a new Record at each joint, so no Record and no window contains a jump in time. `joints.py`
lists the joints, and `find_joints.py` shows how they were found. Most joints are in the stairs activities, so
Records of these activities are short: at most 64 seconds, against 180 seconds for most others. The position of
a window in its Record therefore says something about the activity.

## Data fixes

- **A misspelled label is corrected (9,000 rows).** The label of walking upstairs is `upsatirs` in
  `Participant_8.csv`, from line 45003 to line 54002, and `upstairs` in the other files. Both become
  `walking upstairs`. The original label is in the source file.

## Known problems in the source

The connector keeps the readings as they are.

- **The phones are not in step.** All phones feel the turns of the body. The rows in which they show these turns
  differ by about the same amount in all activities of a participant. The table shows how much later than the
  belt phone each phone shows them, in seconds. The values are medians over five activities. Single activities
  are usually within 0.2 seconds of them. In the file of participant 2, the wrist phone is 4.4 seconds ahead of
  the phone in the right pocket.

  | Participant | Left pocket | Right pocket | Wrist | Upper arm |
  | ---: | ---: | ---: | ---: | ---: |
  | 1 | −0.2 | 0.3 | 0.3 | 0.2 |
  | 2 | 0.1 | 1.4 | −3.0 | −1.1 |
  | 3 | −0.1 | −0.5 | −0.3 | −0.4 |
  | 4 | 0.0 | −0.5 | −0.4 | 0.5 |
  | 5 | 0.4 | 0.3 | 0.4 | 0.2 |
  | 6 | −0.8 | 0.2 | 0.4 | 0.3 |
  | 7 | 0.6 | 0.8 | −0.1 | 0.0 |
  | 8 | −0.3 | −0.1 | −0.3 | 0.2 |
  | 9 | −0.4 | 0.0 | −0.2 | −0.4 |
  | 10 | −0.3 | −0.2 | −0.3 | 0.0 |

- **The accelerometers stop at about 2 g (19.6 m/s²).** Jogging and stairs go beyond this limit. The table shows
  the share of rows in which at least one axis is at 19.4 m/s² or more. It is 0 for standing and sitting, and
  below 0.01% for biking. The highest share is 22.4%, for the wrist phone of participant 2 while jogging.
  One example is line 18004 of `Participant_1.csv`.

  | Activity | Left pocket | Right pocket | Wrist | Upper arm | Belt |
  | --- | ---: | ---: | ---: | ---: | ---: |
  | jogging | 14.9% | 11.2% | 17.5% | 12.0% | 7.0% |
  | walking downstairs | 1.4% | 0.7% | 1.8% | 1.1% | 1.2% |
  | walking | 0.8% | 0.6% | 0.0% | 0.0% | 0.1% |
  | walking upstairs | 0.3% | 0.1% | 0.1% | 0.0% | 0.0% |

- **Linear acceleration is sometimes wrong at rest.** It should be near 0 when a phone does not move. In 54 of
  the 498 windows of 6 seconds in which the wrist phone rests, its mean is more than 1 m/s². One example is
  sitting in `Participant_4.csv` from line 27003, with a mean of about 8.4 m/s².
- **Metal disturbs the magnetometer.** The magnetic field of the earth is about 50 µT. The belt phone shows more
  than 100 µT in 53% of the sitting rows, and a mean of 398 µT for participant 2, probably because of the chair.
  This can give the activity away without any movement. The magnetometer is also about 0.1 seconds behind the
  gyroscope of the same phone.
- The phones in the pockets, on the wrist and on the arm were worn with the top of the screen
  down. The x axis of the belt phone points up, but down for participant 8.
