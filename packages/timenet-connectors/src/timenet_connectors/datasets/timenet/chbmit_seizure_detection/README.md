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
| train | 14 | 434 | 690 | 125 | 653,553 | 2,351 (0.36 %) |
| validation | 4 | 98 | 141 | 29 | 133,072 | 431 (0.32 %) |
| test | 4 | 132 | 131 | 28 | 123,587 | 467 (0.38 %) |
| all | 22 | 664 | 962 | 182 | 910,212 | 3,249 (0.36 %) |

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

The split was chosen once, by hand, and is fixed so that results stay comparable between runs:
validation (chb03, chb10, chb14, chb23) and test (chb05, chb13, chb20, chb22) each hold four
subjects and about 15 % of the seizures. chb12, with 40 seizures and three montage changes, stays
in train. With four subjects each, results on validation and test vary much from one subject to
the next.

### The localization task, again, with a split

Each record gets the localization task of the parent again, with the split of its subject. An
import keeps the split of a task as it is, so the connector builds the task from the imported
seizure annotations, with the same targets and the same exhaustive mode.

The paper's own measures fit this task, not the window tasks: the share of seizures found, the
delay after the marked onset, and the false detections per 24 hours.

### Window tasks: 6 to 10 s, half overlapping, labelled by any overlap

One `ClassificationTask` per window, with the labels `seizure` and `no seizure`.

- **Length.** Each window lasts a whole number of seconds from 6 to 10, drawn at random. The paper
  notes that "electroencephalographers require an EEG abnormality to persist and evolve for a
  minimum of 6-10 seconds before considering the abnormality a seizure", and its classifier
  decides on 6 s of EEG. Varying the length within that range shows a model more than one view of
  the same EEG. The length of each window is in its scope, so results can be broken down by it.
- **Overlap.** The next window starts half the length of the previous one later, rounded down to
  a whole second, so neighbouring windows share about half their EEG. A seizure onset then falls
  at different places in different windows, and each second appears in about two windows. The
  windows of one split are therefore not independent samples. No window crosses a split.
- **Reproducible.** The draws of a file are seeded by its name, so each build gives the same
  windows. The first window starts at the file start. The stretch after the last window, too
  short for the next drawn length, gets no task.
- **Any overlap.** A window is `seizure` when it overlaps a marked seizure by any amount. Time just
  before or after a seizure is `no seizure`.
- **`seizure_overlap`.** Each window task carries an annotation of that name: the seconds of its
  window that a marked seizure covers, from 0 to the window length. The marks and the windows are
  whole seconds, so the overlap is too. A consumer can apply a stricter rule with it, such as at
  least half the window. A prompt shows no annotation of the task itself, so it does not give the
  label away.

### No balancing

About 1 window in 280 is `seizure`, the rate of the recordings. Validation and test keep it, so
the false alarms a model raises stay visible. A training recipe that wants balanced batches can
sample by label: each task holds its label, its `seizure_overlap`, its split, its scope, and its
record, which names the subject, the case and the file and holds the `seizure` annotations, so a
recipe can also pick negatives close to a seizure.
