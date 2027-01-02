# WESAD

`wesad/wesad` holds WESAD, the Wearable Stress and Affect Detection dataset. Fifteen subjects wore
a chest device and a wrist device through a laboratory protocol of baseline, amusement, stress and
meditation conditions. The dataset supports stress and affect detection from physiological and
motion signals.

The connector downloads the 2.1 GB archive that the dataset's web page links as the ICMI'18 release,
and checks it against the SHA-256 in the dataset card.

## The source data

The archive's `WESAD/` directory holds one folder per subject, `S2` to `S17`. S1 and S12 are
missing: the authors discarded them for sensor malfunction. Each folder holds:

| File | Content |
| --- | --- |
| `SX.pkl` | The authors' synchronized recording of both devices, with the protocol labels |
| `SX_readme.txt` | Age, height, weight, gender, dominant hand, study pre-requisites, notes on data quality |
| `SX_quest.csv` | The protocol schedule and the self-report questionnaires |
| `SX_respiban.txt` | The RespiBAN's raw recording, in device units |
| `SX_E4_Data.zip` | The Empatica E4's own files, each with its start time in Unix seconds |

A RespiBAN Professional on the chest recorded ECG, EDA, EMG, respiration (chest expansion),
temperature and three-axis acceleration, all at 700 Hz. An Empatica E4 on the non-dominant wrist
recorded blood volume pulse at 64 Hz, three-axis acceleration at 32 Hz, and EDA and skin
temperature at 4 Hz. The two devices have separate clocks. The authors synchronized them with a
double-tap gesture and published the result as `SX.pkl`, which is the connector's source for every
signal it stores, except heart rate.

In the pickle, the chest signals are in physical units: acceleration in g, ECG and EMG in mV, EDA in
µS, respiration in percent, temperature in °C. The wrist acceleration is in the E4's units of 1/64 g,
the wrist EDA in µS and the wrist temperature in °C. The blood volume pulse has no physical unit.

The pickle's `label` array gives the protocol condition of each 700 Hz sample: 0 for undefined or
transient, 1 baseline, 2 stress, 3 amusement, 4 meditation. The readme says to ignore 0 and the
codes 5 to 7.

The pickle has no timestamps. Its wrist acceleration is a stretch of the E4's `ACC.csv`, which has
one, so the stretch's position in that file gives the pickle's start time.

## The TimeNet dataset

### Records

The connector creates one Record for each subject: 15 Records. Each Record has two Sources:

| Source | Signals | Rate | Unit |
| --- | --- | --- | --- |
| `RespiBAN Professional` | `acc_x`, `acc_y`, `acc_z` | 700 Hz | `standard_gravity` |
| | `ecg`, `emg` | 700 Hz | `millivolt` |
| | `eda` | 700 Hz | `microsiemens` |
| | `resp` | 700 Hz | `percent` |
| | `temp` | 700 Hz | `degree_Celsius` |
| `Empatica E4` | `acc_x`, `acc_y`, `acc_z` | 32 Hz | `standard_gravity` |
| | `bvp` | 64 Hz | `dimensionless` |
| | `eda` | 4 Hz | `microsiemens` |
| | `temp` | 4 Hz | `degree_Celsius` |
| | `hr` | 1 Hz | `1 / minute` |

Every signal keeps its native rate. The connector stores float32 values. It converts the wrist
acceleration from 1/64 g to g, which is exact in float32, and changes no other value. Both Sources
start at the Record's time zero, as the pickle synchronizes them. The Record's origin is the
pickle's start time on the E4's clock. Its time span ends with the latest signal: usually the last heart
rate sample, whose one-second window can end up to a second after the chest recording.

The pickle's chest values include a few samples that are not physiological, and the connector keeps
them as they are. In S3, about 80 samples (0.1 s in total) read the RespiBAN's raw zero on every
channel: temperature −273.15 °C, respiration −50 %, acceleration −6.6 g, and ECG and EMG at their
range limit of ±1.5 mV. ECG also touches ±1.5 mV in under 0.0005 % of the samples of most subjects.

A build has 15 Records and takes about 660 MB in a local registry.

`hr` is the E4's own heart rate from `HR.csv`, which Empatica derives from the blood volume pulse.
The WESAD readme calls `HR.csv` derived data and says to ignore it for this dataset. The connector
keeps it, with a `derived` annotation on the Signal, because heart rate is a common model input and
cannot be recomputed exactly from the published blood volume pulse. It keeps the `HR.csv` samples
that start inside the synchronized recording.

Each Source has two static annotations, `device` and `placement` (`chest`, `non-dominant wrist`).

### Annotations

| Key | Where | Value |
| --- | --- | --- |
| `condition` | Record, with a time interval | `baseline`, `stress`, `amusement` or `meditation`, one per run of the label |
| `subject_ids` | Record | The subject, such as `S2` |
| `age`, `height`, `weight` | Record | From the subject's readme, in years, cm and kg |
| `gender`, `dominant_hand` | Record | From the subject's readme |
| `data_quality_notes` | Record | The readme's additional notes, when it has any |
| `derived` | the `hr` Signal | `true`, with a description of its origin |

The two meditation runs of the protocol are two `condition` intervals. Runs of the codes the readme
says to ignore get no annotation.

### Tasks

The dataset has no tasks yet. The WESAD paper's benchmarks classify windows as baseline, stress or
amusement (or stress versus non-stress) with leave-one-subject-out evaluation. They can be added as
classification tasks over the `condition` intervals.

## What the connector leaves out

- `SX_respiban.txt` and the E4's `ACC.csv`, `BVP.csv`, `EDA.csv` and `TEMP.csv`: the pickle holds the
  same values, synchronized.
- `IBI.csv` and `tags.csv`: the readme calls them derived or irrelevant to the dataset.
- `SX_quest.csv`: the protocol schedule duplicates the labels, and the self-reports (PANAS, STAI,
  SAM, SSSQ) can be added later as annotations.

## License

The dataset's web page allows use "for scientific, non-commercial purposes", with credit to the
owners in any publication. No SPDX license matches these terms, so the card says `OTHER` and links
the page.

Anyone can download the archive without an account, so the card says `access: open`. The terms
say nothing about redistribution, so a built copy shouldn't be published to the hosted registry or
shared elsewhere unless the authors agree. Build it yourself with `timenet-build build wesad/wesad`.
Mirrors that list WESAD under CC BY 4.0 don't match the terms on the authors' page.
