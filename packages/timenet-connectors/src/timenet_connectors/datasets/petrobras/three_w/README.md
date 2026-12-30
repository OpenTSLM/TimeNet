# 3W

3W is a dataset of rare undesirable events in offshore oil wells. Petrobras publishes it. This
connector reads version 2.0.0 from Figshare.

Each file of the release is one instance: a recording of a real well, a simulation, or a curve that
experts drew by hand. All instances have one value per second.

## Records

Each instance becomes one Record with these parts:

- One Signal for each of the 27 process variables that has a value. Units and descriptions come from
  `dataset.ini` in the release. The descriptions also say where each sensor or valve is, after
  Figure 1 and Table 2 of the [dataset paper](https://arxiv.org/abs/2507.01048). Values are
  unchanged, and gaps are nulls. The nine `ESTADO-*` signals encode valve states as 0 for closed,
  1 for open and 0.5 for any other state. A real instance has 11 Signals (median).
- `provenance`, `well` and `event_type` annotations. The event type is the folder that holds the file.
- `event_phase` intervals from the `class` column: `normal`, `transient` or `steady`. The transient
  phase is the change from normal operation to the steady phase of the event.
- `well_status` intervals from the `state` column, with the names of Table 5 in the paper. The status
  is a second expert label and not a sensor.

The metadata holds the name of the instance and its first timestamp. The name includes the folder,
because the release numbers its simulations from 1 again in each folder. The release states no time
zone.

## Tasks

| Task | Count | Question |
| --- | --- | --- |
| Classification | 2,165 | Which of the ten event types does the recording show? |
| Temporal localization | 1,122 | When is the transient phase of the event? |

Severe slugging and flow instability have no transient phase in 3W.

## Split

The archive includes a five-fold split for event 2 in `folds/folds_clf_02.csv`. Only 16 of its
166 recordings remain in this release, and the same well appears in several folds.

This connector splits by well, so a well is never in two splits. Events 1, 3, 5 and 6 were recorded
in only two or three wells, and random splits by well often leave them out of
the test split. The wells of each split are therefore fixed in `connector.py`, so that the test split
has real instances of every event type.

Simulations are only for training. Many of them are nearly identical, so simulations in the validation
split would mostly repeat the training split.

| Event type | Train, simulated | Train, real | Validation, real | Test, real |
| --- | ---: | ---: | ---: | ---: |
| 0 Normal Operation | 0 | 461 | 28 | 105 |
| 1 Abrupt Increase of BSW | 114 | 3 | 0 | 1 |
| 2 Spurious Closure of DHSV | 16 | 16 | 3 | 3 |
| 3 Severe Slugging | 74 | 31 | 0 | 1 |
| 4 Flow Instability | 0 | 254 | 10 | 79 |
| 5 Rapid Productivity Loss | 439 | 6 | 4 | 1 |
| 6 Quick Restriction in PCK | 215 | 3 | 0 | 3 |
| 7 Scaling in PCK | 0 | 25 | 2 | 9 |
| 8 Hydrate in Production Line | 81 | 10 | 2 | 2 |
| 9 Hydrate in Service Line | 150 | 9 | 2 | 3 |

## Data fixes

- **Hand-drawn instances are left out (20 instances).** `dataset.ini` gives the unit of every pressure
  as pascal. The hand-drawn instances do not follow it. For example, `P-PDG` has a median of about 258
  in these files, and more than 10,000,000 in real wells with a working gauge. The release does not
  state the unit that they have. The files are in folders `1` and `7` of the archive.
- **Instances without the label of their event get no task (43 instances).** These real instances are
  in folder `9`, Hydrate in Service Line, but all their labelled seconds are normal operation. One
  example is `9/WELL-00010_20180517000402`. Their Records are kept.

## Known problems in the source

The connector keeps these values as they are.

- 130 instances have readings that are physically impossible: pressures below 0 or above 1,000 bar,
  temperatures below -40 °C or above 200 °C, a choke opening of -99.99%, or a gas lift flow below
  -1 m³/s. Examples are `T-PDG` at -999 °C in 28 instances of `WELL-00001`, and `P-PDG` at -1.18e42 Pa
  in 3 instances of `WELL-00006`. The second value is too large for float32.
- `P-JUS-CKP` is `P-JUS-CKGL` times 100 in the 3 instances of `WELL-00026` that have both.
- Many gauges do not work. `P-PDG` is 0 for the whole instance in 533 of the 827 real instances that
  have it.
- The first hour of each real recording is unlabelled. Earlier recordings of the same well can
  label the same readings as an event. In the test split, almost the entire first hour of three
  normal recordings matches readings labelled Flow Instability in the previous recording.
  In the training split, the first 30 minutes of a scaling recording overlap event 1.

  | Unlabelled start | Earlier recording with identical readings | Overlap |
  | --- | --- | ---: |
  | `0/WELL-00001_20170422030000` | `4/WELL-00001_20170422010000` | 3,575 s |
  | `0/WELL-00001_20170626090246` | `4/WELL-00001_20170626070000` | 3,409 s |
  | `0/WELL-00004_20140806210033` | `4/WELL-00004_20140806190021` | 3,568 s |
  | `7/WELL-00006_20180618103000` | `1/WELL-00006_20180617190257` | 1,801 s |

- The values of real wells were interpolated to one value per second by the system that stored them,
  as the paper describes.
- The paper names 42 wells, but the files are from 40. No instance is from `WELL-00017` or
  `WELL-00018`.
