# OpenMHC (minute-level days)

`openmhc/openmhc-daily` holds the minute-level days of OpenMHC, the open benchmark release of the
MyHeart Counts study, in which 11,894 participants shared Apple HealthKit data from their iPhone and
Apple Watch. OpenMHC also publishes OpenMHC-XS, a 593-participant development subset with the same
layout: [`openmhc/openmhc-xs-daily`](../openmhc_xs_daily/README.md) builds it with this connector.

OpenMHC is shared on Harvard Dataverse under Stanford's research use agreement, behind a guestbook. The hosted
registry does not serve it, and the connector does not download it. Request access at the
`access_url` of the dataset card, install the release (the OpenMHC repository's `DATASET.md` shows
how; the connector needs only the `daily_hf` archive and the small metadata files), and point `OPENMHC_DATA_DIR`, or OpenMHC's own `MHC_DATA_DIR`, at the release root: the folder
that holds `dataset_version.json`. Then build the dataset yourself:

```bash
OPENMHC_DATA_DIR=/path/to/data-full timenet-build build openmhc/openmhc-daily
```

The agreement also covers what you build. It allows non-commercial research use only. Each person
must register, even within one organization. Nothing derived from the data that would let others
obtain it may be shared. A build is such a copy, so keep it in a location only you can read, and
don't publish it to a hosted or shared registry. The agreement covers OpenMHC and all of its
subsets, OpenMHC-XS included.

## The source data

The connector reads three parts of the release root:

| Path | Content |
| --- | --- |
| `dataset_version.json` | The variant (`full`) and the data revision, a UTC timestamp |
| `splits/sharable_users_seed42_2026.json` | The benchmark's train, validation and test participants |
| `processed/daily_hf/` | One row per participant-day, as Hugging Face `datasets` Arrow files |

Each row of `processed/daily_hf` holds a participant, a date without a time zone, a `values` matrix
of 19 channels by 1440 minutes, and per-day summaries such as `total_nonwear_minutes`. The release
keeps only the days that pass OpenMHC's quality filter, so a participant's days have gaps.

The channels, in the order of the `values` rows:

| Channels | Content | Values |
| --- | --- | --- |
| `hk_iphone:…StepCount`, `hk_watch:…StepCount` | Steps per minute | count |
| `hk_iphone:…DistanceWalkingRunning`, `hk_watch:…DistanceWalkingRunning` | Distance per minute | meters |
| `hk_iphone:…FlightsClimbed` | Flights climbed per minute | count |
| `hk_watch:…HeartRate` | Heart rate | beats per second |
| `hk_watch:…ActiveEnergyBurned` | Active energy per minute | calories (not kilocalories) |
| `sleep:asleep`, `sleep:inbed` | Sleep state | 0 or 1 |
| `workout:HKWorkoutActivityType…` (10 types) | Workout in progress | 0 or 1 |

OpenMHC's `channel_units` column says `bpm` for heart rate, but the values are beats per second: in
OpenMHC-XS their median is about 1.1. The active energy values are small calories per minute, as
`channel_units` says (`cal/min`), with a median near 400 in active minutes.

NaN marks a minute where HealthKit recorded nothing for the channel: whole channel-days are often
NaN. A zero is a recorded zero, and for the step, distance and energy channels it also covers minutes
when the device was not worn. The release does not tell the two apart.

## The TimeNet dataset

### Records

The connector creates one Record for each run of consecutive days of a participant. A missing day
starts a new Record. Each Record has one sample per minute and three Sources:

| Source | Signals |
| --- | --- |
| `iPhone` | the three `hk_iphone:` channels |
| `Apple Watch` | the four `hk_watch:` channels |
| `HealthKit sleep and workouts` | the two `sleep:` and ten `workout:` channels |

Signals keep OpenMHC's channel names. The quantity channels are float32 in the units above
(`count / minute`, `meter / minute`, `1 / second`, `calorie / minute`). The state channels are
booleans. NaN becomes null, and the connector changes no other value: it neither turns zeros into
nulls nor converts heart rate to beats per minute. Those choices belong to the user of the data.

The dates have no time zone, so a Record's origin has no absolute timestamp. All Records of a
participant share one origin at the participant's first day, so the gaps between them stay exact.
The `first_day` annotation gives each Record's first local date.

A build of release `2026-11-01T16:55:53.793587Z` has 127,792 Records covering the 2,822,500 days of the
11,894 participants, and takes about 9 GB in a local registry. A Record spans about 22 days on average.
The build reads the release once and took about 5 hours on one core.

### Annotations

| Key | Where | Value |
| --- | --- | --- |
| `subject_ids` | Record | The participant's OpenMHC id |
| `split` | Record | `train`, `validation` or `test`, from the release's split file |
| `first_day` | Record | The local date of the Record's first minute |
| `nonwear_minutes` | Record, with a one-day interval | The day's `total_nonwear_minutes` |

### Tasks

The dataset has no tasks yet. OpenMHC's benchmark tracks (participant-level prediction, imputation,
forecasting) use labels and masks that the release ships separately; they can be added later.

## Checks

The connector refuses a release whose marker names another variant or another revision than the
dataset card, a split file that puts a participant in two splits, a participant with two rows for
one date, and a row whose channels differ from the 19 above.
