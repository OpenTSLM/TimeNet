# CHB-MIT: the decisions of this connector, and the inconsistencies of the release

The CHB-MIT Scalp EEG Database (PhysioNet `chbmit` 1.0.0) holds days of scalp EEG from children
with intractable seizures, recorded at Children's Hospital Boston. This document states what the
connector builds, and each place where the release disagrees with itself or with its own page.

*(measured)* marks a number that comes from the release files, not from the dataset page.

## What a build holds

| | count |
| --- | --- |
| cases | 23 (chb01 to chb23) |
| subjects | 22 (chb21 is chb01) |
| records, one per EDF file | 664 |
| marked seizures | 182 |
| `TemporalLocalizationTask`, one per record | 664 |

All counts are *(measured)*.

## Decisions

### One record is one EDF file

Each EDF file is one continuous recording. The files of a case have gaps between them, from 2 s to
four days *(measured: chb10)*. A TimeNet signal cannot contain a gap yet (TNET-167), so each file
becomes its own record.

The records of one case share one `TimeOrigin`, at the start of the earliest file of the case.
Each file starts at its offset from that origin, which the EDF header clocks give. A consumer thus
sees the files of a case on one timeline, with each gap. The record metadata holds `case_id` and
`file_name`.

### The dates are not real

The release replaced every date with a surrogate and kept the time between the files of a case.
EDF requires a start date in every header, so the release had to state one. The shared origin of a
case has no timestamp, because a timestamp claims a real point in time. The connector reads the
header clock to place each file, which crosses midnight correctly because the header states a date.
It keeps that clock as the `recording_start_local` annotation of each record, whose description
says that the date is a surrogate. The summary clock does not wrap: it counts hours past 24, up to
27.

### Channels come from each file

The montage changes between files in chb04, chb09, chb11, chb12, chb13 and chb15 to chb19
*(measured)*. The connector reads the labels of each file from its own header, checks them
against the channel list that the summary states for that file, and maps each label to a spec.
An unknown label stops the build.

- Bipolar (`FP1-F7`) and referential (`FC1-Ref`, `F7-CS2`, `CZ`) leads are EEG.
- `ECG` and `EKG1-EKG2` are ECG, `LOC-ROC` is EOG and `VNS` is the vagus nerve stimulator
  channel. The release documents neither `EKG1-CHIN` nor `LUE-RAE`, so both get a generic
  biopotential spec.
- chb12 writes `01` where the 10-20 system writes `O1`. The signal keeps the label as written.
- The placeholders `-` and `.` become no signal. All 1791 of them hold only zeros *(measured over
  every file of chb01 to chb23)*.

### `T8-P8` is often written twice, and both become signals

633 of the 664 files list `T8-P8` twice *(measured)*. The first is in the right temporal chain of
the double banana (FP2-F8, F8-T8, T8-P8, P8-O2). The second closes the extra chain through the
low temporal electrodes (P7-T7, T7-FT9, FT9-FT10, FT10-T8, T8-P8). 28 files list it once (22 of
them in chb13), and 3 chb12 files with referential leads do not list it *(measured)*.

In 583 of the 633 files the second is a byte-identical copy *(measured)*. In chb12_32 to chb12_42
and in the 39 chb15 files it differs *(measured)*. The gain differs (0.88 in chb12, 1.07 in
chb15), and so does the signal above about 13 Hz (chb12) or 60 Hz (chb15). chb12 is also one
sample late. Below those frequencies the two agree. This looks like a separate amplifier input
that recorded the same electrode pair. The release does not say.

The connector keeps both. The first keeps the name `T8-P8`, so selecting `T8-P8` works the same in
every file that has it. The second is `T8-P8 (2)` in every montage. Its header position (23, 28 or
29) varies, so the name does not use it.

### Tasks: only what the release states

The connector adds what the release states, and no task modelling of its own.

- **Where are the seizures?** One exhaustive `TemporalLocalizationTask` for each record: unmarked
  time holds no seizure, and a file with no seizure gets an empty target that states this answer.
  The release supports that claim:
  - The dataset page: "the beginning ( [ ) and end ( ] ) of each seizure is annotated".
  - The paper that ships with the release (Shoeb and Guttag, ICML 2010, `shoeb-icml-2010.pdf`)
    describes the marks of its own data set as "events that were judged to be clinical seizures by
    experts", and calls a one-hour segment without one a "non-seizure record". So the marks are the
    clinical seizures as experts judged them, not every electrographic event. That data set is
    close to the release, not the same: 916 hours from 23 pediatric patients and one adult, with 173
    seizures. The release holds 962 hours and 182 seizures in chb01 to chb23 *(measured)*.
  - Each summary states the number of seizures of each file, zero included. The parser checks
    the seizures it lists against that number.
- The seizure intervals are also whole-record `seizure` annotations on each record.
- No task has a prompt. The release states no question in words.

The paper's own task is the detection of seizure onsets. It trains and tests one detector per
patient, and scores it per seizure: the share of seizures found, the delay after the marked onset,
and the false detections per 24 hours of non-seizure records. A task that asks about windows of a
fixed length, and the rule that labels such a window, are not part of the release. A derived
dataset can add them.

### No split

The release defines no split, and the paper evaluates within each patient, so no task has a split.
Each record names its subject in the `subject_ids` annotation, and chb21 names chb01, the same
child (see the dataset page). A derived dataset that splits by subject reads it there.

## Inconsistencies of the release

### chb24 is left out

The page says the records "include 198 seizures (182 in the original set of 23 cases)", and
"Case chb24 was added to this collection in December 2010, and is not currently included in
SUBJECT-INFO." The connector builds the original 23 cases and leaves chb24 out:

- Its summary states no file times and leaves out 10 of its 22 files. For those files the release
  states no seizure count, so an exhaustive task over them would rest on nothing.
- The one disagreement between a `.seizures` file and a summary is in chb24: `chb24_21` starts its
  seizure at 2804 s in the summary and at 2404 s in the `.seizures` file *(measured)*.
- `SUBJECT-INFO` has no row for it, so its subject is unknown. It may be one of the other 22.
  The page states this gap itself.

Reading the `.seizures` files, which the dataset page names as the annotations, for every case
would cover all 22 files of chb24. The disagreement in `chb24_21` would still need a decision.

### `RECORDS-WITH-SEIZURES` lists the wrong file once

It lists `chb07_18`, and the summary and the `.seizures` file both place that seizure in
`chb07_19` *(measured)*. The seizure starts at 13688 s, and chb07_18 lasts 12060 s. The connector
reads the summary and does not read `RECORDS-WITH-SEIZURES`. For chb01 to chb23, the 129 `.seizures`
files agree with the summary to the second *(measured)*.

### `chb09_08` numbers the end of its second seizure as the first

Its entry writes `Seizure 2 Start Time: 9196 seconds` and then `Seizure 1 End Time: 9267
seconds`. Its `.seizures` file places that seizure at 9196 s to 9267 s *(measured)*. The parser
pairs each onset with the end on the next seizure line and does not read the number of an end.
It checks the number of each onset, and refuses a count stated twice, an end with no onset and
two onsets in a row.

### `chb17b_69.edf` holds 256 bytes after its last record

The file holds all 3600 records its header states, then 256 zero bytes *(measured)*. The shared
EDF reader reads the stated records, leaves those bytes out, and logs a warning. A file that has
fewer records than its header states still stops the build.

### File order is not time order twice

`chb03_25` starts before `chb03_24`, and `chb02_16+` sorts before `chb02_16` but starts after it
*(measured)*. Records follow the file names, and the offset of each file follows the clock.
