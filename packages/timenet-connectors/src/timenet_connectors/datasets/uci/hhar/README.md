# HHAR

HHAR (Heterogeneity Activity Recognition) is a study of how much motion sensors differ between
devices. Nine people wore eight phones and four smartwatches at the same time during six
activities. This connector reads the archive that the UCI Machine Learning Repository publishes.

The archive has two parts. The connector converts `Activity recognition exp.zip`, which has the
activities. `Still exp.zip` has recordings of devices that lie still, and no activities.

## Records

Each continuous recording of one device becomes one Record (6,998 Records) with these parts:

- `accelerometer_x`, `accelerometer_y` and `accelerometer_z` in m/s², including gravity, and
  `gyroscope_x`, `gyroscope_y` and `gyroscope_z` in rad/s. Values are unchanged. The two sensors
  have different time axes, because they have different rates and times. The Samsung Galaxy S+ has
  no gyroscope readings.
- `device`, `placement` and `subject_ids` annotations. The paper says that the phones were in a
  tight pouch around the waist, and that two watches were worn on each arm. It does not say which
  watch was on which arm. While people sit or stand, gravity is mostly along the z axis of the
  phones, so the phones lay flat with the screen up.
- `activity` intervals, one for each labelled stretch: `biking`, `sitting`, `standing`, `walking`,
  `walking upstairs` and `walking downstairs`. Time with the label `null` has no interval.

The directions of the axes follow from the recordings in `Still exp.zip`: x points to the right
side of the device, y to its top, and z out of the screen.

The metadata holds the name of the device and the range of the `Index` column for each sensor, so
every reading can be found in the CSV files.

| Device | Readings per second (accelerometer / gyroscope) | Windows with a task |
| --- | ---: | ---: |
| LG Nexus 4 (2) | 198 / 198 | 3,830 |
| Samsung Galaxy S3 (2) | 98 / 200 | 3,789 |
| Samsung Galaxy S3 mini (2) | 99 / 98 | 1,890 |
| Samsung Galaxy S+ (2) | 64 / none | 5,214 |
| LG G Watch (2) | 202 / 202 | 1,725 |
| Samsung Galaxy Gear (2) | 100 / 100 | 110 |

### Time

The files have two times for each reading. `Creation_Time` is the time of the reading on the clock
of the device. `Arrival_Time` is the time at which the application received it, on a clock that all
devices share.

- **Order.** The CSV files are sorted by arrival, and readings that arrived together are often in
  the wrong order. The `Index` column has the original order, which the connector uses. In the
  files, `Index` falls 836,284 times from one row to the next. The first case is in line 11 of
  `Phones_gyroscope.csv`.
- **Distance between readings.** It comes from `Creation_Time`.
- **Breaks.** A new Record starts where the creation time runs backwards, where both sensors have
  no reading for more than one second, or where the delay between the two times changes by more
  than 50 ms and stays different. The delay shows pauses in which the clock of the device stood
  still. Most gaps are either shorter than one second, or pauses of 4 to 6 seconds. The clocks of
  the Nexus phones were often set back by a fraction of a second, which also starts a new Record.
  As a result, 4,621 Records are shorter than 6 seconds.
- **Position in the session.** The Records of a participant share one time origin. The position of
  a Record comes from the arrival time of the reading with the shortest delay. The movement in the
  readings of different phones agrees to within 0.9 seconds. The order of the readings inside a
  Record is always right. Between two Records it is only as exact as this position: 161 times, a sensor
  starts a Record before its last reading in the previous one, by 5 milliseconds in the median and by
  at most 571. One example is `Index` 225597 of the accelerometer of user e and device
  `nexus4_2`, which starts 384 milliseconds before `Index` 225596.

## Tasks

Each task asks which of the six activities the person is doing in a window of 6 seconds of one
device. The windows do not overlap. They start at the beginning of each labelled stretch, and the
rest of a stretch has no task. Every sensor of the device must have readings in the whole window,
without a gap of more than one second. This leaves out 4 windows. Of the 16,558 windows, 1,299
have a gap of more than 0.1 seconds.

The tasks are not independent. The eight phones of a participant were in the same pouch and
recorded the same movement, so up to eight tasks show the same six seconds.

## Split

The release has no split. This connector splits by participant, so a participant is never in two
splits. Only participants a to f wore a watch with usable labels during all six activities.
Participants c and e are therefore for testing and d for validation. The other six are for
training. The two test participants were recorded on different days.

| Activity | Train | Validation | Test |
| --- | ---: | ---: | ---: |
| Biking | 1,745 | 253 | 579 |
| Sitting | 2,052 | 360 | 736 |
| Standing | 1,789 | 348 | 656 |
| Walking | 2,137 | 413 | 798 |
| Walking downstairs | 1,435 | 210 | 492 |
| Walking upstairs | 1,646 | 312 | 597 |

Do not combine this split with that of `opentslm/har-cot`. HAR-CoT has windows of the same
recordings without participants, so its training windows can come from the test participants of
this dataset. The same holds for `bash-lab/sensorcaps` and `bash-lab/opensqa`.

## Data fixes

- **The activity labels of watches that sent their readings late are left off (13 sessions of a
  watch).** The labels were set when a reading arrived, not when it was made. Most devices
  delivered their readings within a fraction of a second. These watches did not:

  - `lgwatch_2` of all participants, and `lgwatch_1` of participants g, h and i, stored their
    readings and sent them in batches up to several minutes later. In `Watch_accelerometer.csv`,
    the 1,056 readings with `Index` 2200 to 3255 of user e and device `lgwatch_2` all arrived
    within 0.5 seconds, but were made in 356 seconds. Where the movement shows the true time,
    between 13% and 94% of the accelerometer labels of a session are wrong. Three of these sessions
    have only one reading.
  - `gear_1` of participant h sent its readings about 12 seconds late during the whole session.

  Their readings (4,839 seconds) stay in the dataset as Records without activities and without
  tasks. Each of these Records has a time origin of its own, because its position in the session is
  not known. The metadata has `delivery` set to `in batches` or `late`. This concerns 693,123 of
  the 16.6 million accelerometer readings, of which 595,285 have a label in the `gt` column.

## Known problems in the source

The connector keeps these values as they are.

- **The order of the activities is similar in all sessions.** People first stood and sat, then
  walked and took the stairs, and biked last. The position of a window in the session therefore
  predicts the activity: a classifier that sees only the start time is right for 86% of the test
  tasks. `VerbosePromptRenderer` writes the start time into the prompt, so use
  `BasicPromptRenderer`, which leaves it out, to evaluate a model. The number of readings and the
  gaps in a window predict little (33%, and 21% for the most common activity).
- **Clipped values.** The accelerometers of the S3 mini, the S+ and the watches stop at about 2 g.
  For example, `y` is 19.296005 in 6,248 readings of user e and device `lgwatch_1`. The gyroscope
  of the Gear stops at 8.7266 rad/s, which is 500 degrees per second.
- **Bias.** The magnitude of the acceleration at rest depends on the device. The median is between
  9.4 m/s² for `s3mini_2` and 10.2 m/s² for `nexus4_1`. The study is about this difference.
- **Repeated readings.** The gyroscope of the S3 has 919 readings with the same time and values as
  the reading before. The accelerometer of the Gear has 295 and its gyroscope 293.
- **A clock jump.** The readings with `Index` 24641 to 24673 of user a and device `nexus4_1` have a
  creation time that is 131,072 seconds too early. They are a Record of their own at the position
  of their arrival.
- **Uncertain gaps on the Nexus phones.** In about 30 places, the creation time of a Nexus phone
  has a gap of 0.3 to 1 seconds that the arrival time does not confirm. The connector keeps the
  creation time there. One example is `Index` 303146 of user a and device `nexus4_2`, with 365
  milliseconds.
- **Devices with few readings.** The Gear watches recorded about 3 seconds in every 30 seconds in
  most sessions, and `s3mini_2` has long pauses. They have 110 and 66 tasks.
- **Labels of the two sensors.** Up to 0.8% of the gyroscope readings of a device have another
  label than the accelerometer at the same time, near the changes of activity. The labels of the
  accelerometer count, also at the edges of a Record: 18,700 labelled readings of the gyroscope come
  before the first or after the last reading of the accelerometer, and no `activity` interval covers
  them. Half of these edges are shorter than 4 milliseconds, 99% are shorter than 0.16 seconds, and
  the longest one has 2.8 seconds. The `gt` column of the source has all labels.
