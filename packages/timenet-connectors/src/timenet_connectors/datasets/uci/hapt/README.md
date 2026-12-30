# HAPT

HAPT is the dataset "Smartphone-Based Recognition of Human Activities and Postural Transitions" of the
University of Genoa and the Polytechnic University of Catalonia. 30 people aged 19 to 48 wore a
Samsung Galaxy S II on the waist. They stood, sat, lay, walked, and walked up and down stairs.
This connector reads the [UCI release 341](https://doi.org/10.24432/C54G7M), version 2.1.

**The sources disagree about the license.** The UCI page states CC BY 4.0, and the card gives that
license. `README.txt` inside the archive says "Any commercial use is prohibited".

The release has two parts: the continuous recordings in `RawData/`, and 561 precomputed features for
windows of them. This connector converts only the recordings.

[UCI HAR](https://doi.org/10.24432/C54S4K) (UCI release 240) is the earlier version of this dataset. It has
overlapping windows of 2.56 seconds from the same recordings, after noise filters, and no
transitions. Models that are trained on UCI HAR have therefore seen the people of this dataset. The
person numbers and the official train and test people are the same in both. `bash-lab/sensorcaps` and
`bash-lab/opensqa` hold windows of UCI HAR without person numbers, so they can contain the test people.

## Records

Each of the 61 experiments becomes one Record, 6.2 hours in total. Person 10 has three experiments
and everybody else has two. The release does not say when the experiments took place, so Records have
no common timeline. Each Record has these parts:

- Six Signals at 50 Hz: `accelerometer_x`, `_y`, `_z` in g, with gravity, and `gyroscope_x`, `_y`, `_z`
  in rad/s. Rate and units come from `README.txt`. Values are unchanged, and none are missing.
- `placement`, `device` and `subject_ids` annotations. The release has no age or sex for each person.
- `activity` intervals from `labels.txt`: walking, walking upstairs, walking downstairs, sitting, standing
  and lying, and the transitions stand-to-sit, sit-to-stand, sit-to-lie, lie-to-sit, stand-to-lie and
  lie-to-stand. 1.7 of the 6.2 hours have no label, mostly between activities.

The metadata holds the name of the experiment, such as `exp01_user01`.

`labels.txt` gives the first and last sample of each interval. The release does not say how it counts
them. This connector counts from 1 and includes the last sample. With the last sample, the intervals
give exactly the 10,929 feature windows of the release, for each person and activity. Without it, they
give 10,908. Counting from 1 agrees best with the published features of the windows.
The release does not describe its filters in full, so the start could still be off by one
sample (0.02 seconds).

### Axes of the phone

The release does not document how the phone was turned. The descriptions of the Signals say what the
recordings show: while people stand, the x axis measures 0.91 to 1.03 g in every recording, so it points
up. The y and z axes are then roughly horizontal, with at most 0.44 g.

The [paper on UCI HAR](https://www.esann.org/sites/default/files/proceedings/legacy/es2013-84.pdf) says that
each person did the protocol twice: first with the phone on the left side of the belt, then with the phone
where the person preferred it. The release does not say where that was. In experiments 18, 20
and 33, gravity on the y axis has the opposite sign while the person lies, so the phone was probably on the
other side of the body.

## Tasks

Each task asks for the activity in a window of 6 seconds. Windows are cut from the start of each
labelled interval and do not overlap. The rest of an interval gives no task, and neither do the nine
intervals of an activity that are shorter than 6 seconds. All windows have the same length, because the
length of an interval depends on the activity. Transitions give no tasks. Only 18 windows would fit into
them.

## Split

The test split has the nine people of the official test split. The official training split has 21 people.
Three of them, 7, 17 and 27, are the validation split. They are every tenth person from number 7 on, and
were not chosen by their data. All activities are in every split.

| Activity | Train | Validation | Test |
| --- | ---: | ---: | ---: |
| walking | 215 | 36 | 104 |
| walking upstairs | 188 | 34 | 99 |
| walking downstairs | 154 | 24 | 78 |
| sitting | 226 | 37 | 99 |
| standing | 244 | 45 | 110 |
| lying | 247 | 41 | 113 |
| All | 1,274 | 217 | 603 |

## Known problems in the source

The connector keeps the data as it is.

- **The time of a window gives hints about its activity.** Everybody did the activities in nearly the same
  order: first the postures, then walking, then the stairs. A classifier that sees only the start
  time of the test windows is right for 56% of them, and the most common activity is 19%.
  `VerbosePromptRenderer` writes the time of a window into the prompt. `BasicPromptRenderer` does not.
- The accelerometer measures up to about 2 g. 136 samples are above 1.99 g on an axis, so
  peaks may be cut off. In the tasks, this affects 21 windows, all of walking downstairs.
- The accelerometer repeats its previous reading on all three axes in 5.8% of the samples, evenly in all
  recordings. The gyroscope does so in 0.08%. The accelerometer probably had a slightly lower
  rate than the 50 Hz of the files.
- All six channels stand still for a moment in `exp27_user13`: the accelerometer in lines 148 to 160, and
  the gyroscope in lines 149 to 152 and 154 to 159.
- The phone moves violently in an unlabelled part of `exp12_user06`, around line 26,280. The gyroscope
  reaches its limit of 10 rad/s there.
- Four recordings have an unlabelled posture or transition. In `exp56_user28` and `exp57_user28`,
  stand-to-lie and lie-to-sit have no label. `exp16_user08` and `exp45_user22` end the postures with
  lie-to-sit and sit-to-stand, and the sitting between them has no label.
- People changed their position within some intervals of lying, for example person 25 in `exp50_user25`,
  lines 4,648 to 6,024.
