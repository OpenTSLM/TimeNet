# CHB-MIT Seizure Detection: TimeNet's task modelling on CHB-MIT

`timenet/chbmit-seizure-detection` adds tasks and a split to the scalp EEG of `physionet/chbmit`.
The parent holds only what the release states: one record per EDF file, the marked seizures, and
one exhaustive localization task per record, with no split. Everything this dataset adds is a
choice of TimeNet, not of the release or of its authors. This document states each choice and why.

The dataset imports every record of the parent. A build needs the parent release in the same
registry, and a written release reads its signals from the parent.

## What a build holds

| split | subjects | files | hours | seizures | window tasks | `seizure` |
| --- | --- | --- | --- | --- | --- | --- |
| train | 14 | 438 | 693 | 125 | 656,407 | 2,161 (0.33 %) |
| validation | 4 | 98 | 141 | 29 | 133,000 | 434 (0.33 %) |
| test | 4 | 128 | 128 | 28 | 120,703 | 660 (0.55 %) |
| all | 22 | 664 | 962 | 182 | 910,110 | 3,255 (0.36 %) |

Each record also gets one `TemporalLocalizationTask`, 664 in all.

## What the tasks are for

They are meant to train a model and to check how well it learned, not to compare with published
results on CHB-MIT. So every split uses the same windows, and no split is balanced.

## Choices

### A split by subject

The release defines no split. The paper that ships with it (Shoeb and Guttag, ICML 2010) trains
and tests one detector per patient, with one record left out at a time. A fixed split cannot
express that. This dataset asks a different question: detect seizures in children the model has
not seen. Each subject is in one split, and chb21 shares the split of chb01, the same child.
chb24 is left out: the parent names no subject for it, and its child may be one of the other 22,
so no split can hold it safely.

The split was chosen by hand, and is fixed so that results stay comparable between runs. Ages and
sexes come from `SUBJECT-INFO` of the release:

| split | subjects (sex, age in years) | seizures |
| --- | --- | --- |
| validation | chb03 (F, 14), chb10 (M, 3), chb14 (F, 9), chb23 (F, 6) | 29 |
| test | chb05 (F, 7), chb08 (M, 3.5), chb13 (F, 3), chb18 (F, 18) | 28 |
| train | the other 14, with 3 of the 5 boys (chb02, chb04, chb15) | 125 |

The rules: validation and test each hold four subjects and about 15 % of the seizures, one boy,
and children of different ages. chb12, with 40 seizures and three montage changes, stays in train.
With four subjects each, results on validation and test vary much from one subject to the next.
The seizures of the test subjects last longer, so 0.55 % of its windows are `seizure`, against
0.33 % in the other splits.

The split does not use `timenet_connectors.splitting`. Its `StratifiedSplitter` draws the groups
at random, so it cannot keep a boy and a spread of ages in each split, and the docs say that only
"the same ordered input, callbacks, seed, and scikit-learn version reproduce the assignment". For
22 subjects, a table in the connector is shorter and does not change.

### The localization task, again, with a split

Each record gets the localization task of the parent again, with the split of its subject. An
import keeps the split of a task as it is, so the connector builds the task from the imported
seizure annotations, with the same targets and the same exhaustive mode.

The paper's own measures fit this task, not the window tasks: the share of seizures found, the
delay after the marked onset, and the false detections per 24 hours.

### Window tasks: 6 to 10 s, half overlapping, labelled by any overlap

One `ClassificationTask` per window, with the labels `seizure` and `no seizure`.

- **Length.** Each window lasts 6 to 10 whole seconds, and the length varies from window to window.
  The paper notes that "electroencephalographers require an EEG abnormality to persist and evolve for a
  minimum of 6-10 seconds before considering the abnormality a seizure", and its classifier
  decides on 6 s of EEG. Varying the length within that range shows a model more than one view of
  the same EEG. The length of each window is in its scope, so results can be broken down by it.
- **Overlap.** The next window starts half the length of the previous one later, rounded down to
  a whole second, so neighbouring windows share about half their EEG. A seizure onset then falls
  at different places in different windows, and each second appears in about two windows. The
  windows of one split are therefore not independent samples. No window crosses a split.
- **Reproducible.** The length of the n-th window of a file comes from a BLAKE2 hash of the file
  name and n, not from a random generator. Every build gives the same windows, in any file order
  and on any Python version. The first window starts at the file start. The parent places each
  file at its offset on the timeline of its case, so the windows of a later file start there. The
  stretch after the last window, too short for the next length, gets no task.
- **`seizure_overlap`.** Each window task carries an annotation of that name: the seconds of its
  window that a marked seizure covers, from 0 to the window length. The marks and the windows are
  whole seconds, so the overlap is too. The connector refuses a parent whose marks are not whole
  seconds.
- **Any overlap.** A window is `seizure` when its `seizure_overlap` is not 0. A seizure that only
  touches the window, and time just before or after a seizure, count as `no seizure`. A consumer
  can apply a stricter rule with the annotation, such as at least half the window.
- **Every signal.** A window task names no signal, so its prompt shows every signal of the file:
  the EEG, the second `T8-P8`, and the ECG, EOG and VNS channels where a file has them.

### What a prompt shows

A prompt shows no annotation of the task itself, so `seizure_overlap` does not give the label away.
It does show where the window lies in its file, and that says a little about the label: 0.46 % of
the windows that start in the first hour of a file are `seizure`, and 0.11 % of those that start
after 90 minutes *(measured)*. The dataset page notes that "occasionally, files in which seizures
are recorded are shorter".

### No balancing

About 1 window in 280 is `seizure`, the rate of the recordings. Validation and test keep it, so
the false alarms a model raises stay visible. A training recipe that wants balanced batches can
sample by label: each task holds its label, its `seizure_overlap`, its split, its scope, and its
record, which names the subject, the case and the file and holds the `seizure` annotations, so a
recipe can also pick negatives close to a seizure.
