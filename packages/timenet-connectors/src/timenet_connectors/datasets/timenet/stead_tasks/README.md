# STEAD Tasks: TimeNet's own tasks on the seismograms of STEAD

`timenet/stead-tasks` cuts short windows from the recordings of `smousavi05/stead`, asks questions
about them, and adds a split. The parent asks for the labels of STEAD on whole recordings of 60 s
and has no split. Everything that this dataset adds is a choice of TimeNet, not of STEAD or its
authors. This document states each choice and what to know before you use the tasks.

The windows are references: the dataset stores no samples, and a written release reads its signals
from the parent. A build needs the parent release in the same registry.

*(measured)* marks a number that comes from the built release. The README of the parent explains the
known problems of STEAD itself.

## What a build holds

| | train | validation | test | all |
| --- | --- | --- | --- | --- |
| earthquake recordings | 824,186 | 103,024 | 103,021 | 1,030,231 |
| noise recordings | 140,774 | 17,596 | 17,595 | 175,965 |
| Which waves arrive in this window? | 3,066,350 | 383,199 | 383,671 | 3,833,220 |
| When does the P or the S wave arrive? | 1,648,226 | 206,021 | 206,021 | 2,060,268 |
| How far away is the earthquake? | 824,186 | 103,024 | 103,021 | 1,030,231 |

A build holds every record in memory and needs at least 30 GB *(measured)*.

## The tasks

They are mainly meant to train a model. The other splits check how well it learned. They do not
follow a published benchmark, so results do not compare with published ones.

### Which waves arrive in this window?

A `ClassificationTask` with the labels `P` and `S`. A window can have both, one or none.

- **Earthquakes.** A recording gives one window for each answer that it can give. If S arrives less
  than a second after P, for example, no window holds only one of them. All windows of a recording
  have the same length, so the length does not hint at the answer. The length is one of those that
  give the most answers.
- **No arrival.** Half of these windows come from noise recordings and half from earthquakes. So "no
  arrival" does not mean "no earthquake", and a window can show strong motion without an arrival.
  The earthquake windows lie up to 5 s after S (94 %), between P and S (5 %) or before P (1 %)
  *(measured)*, because P arrives too early in most recordings for a window before it. Only half of
  the earthquake recordings, picked by a hash, give such a window. Otherwise 36 % of all windows
  would have no arrival, not 27 %.
- **Noise.** Each noise recording gives three windows that do not overlap. Their lengths follow
  those of the earthquake windows.

| answer | share of the windows *(measured)* |
| --- | --- |
| P | 23.4 % |
| S | 24.7 % |
| P and S | 24.7 % |
| none, in an earthquake recording | 13.4 % |
| none, in a noise recording | 13.8 % |

### When does the P or the S wave arrive?

A `TemporalLocalizationTask` for each arrival, in a window that holds it at a random position. The
mode is `SPARSE`, because some recordings hold a second earthquake that STEAD does not mark. The
time counts from the start of the recording, not of the window, and the prompt says so. 194 arrivals
in the first 2 s of a recording have no task, because no window can hold them *(measured)*.

### How far away is the earthquake?

A `ScalarPredictionTask` on the whole recording. The answer is the distance from the epicenter in
km.

## Choices for all windows

- **Length.** 5 to 15 whole seconds.
- **Arrivals.** The arrival that a question asks for is at least 0.5 s from both edges, so that the
  window shows it clearly. In "Which waves arrive?" this holds for P and S. In "When does P
  arrive?", S can be closer to an edge, and the other way round.
- **No window shows the first and last 1.5 s of an earthquake recording, or 3 s of a noise
  recording.** Many recordings fade in from exactly 0 and out again. In earthquake recordings the
  fade is over after about 1.25 s, in noise recordings after 2.5 to 3 s. A window that starts early
  mostly holds only P, and a long fade shows noise, so the fade would give the answer away. The
  distance task shows the whole recording, with the fades.
- **Reproducible.** Each length and each start comes from a BLAKE2 hash of the `trace_name`. Every
  build gives the same windows.
- **No accelerometers.** The 59,461 recordings with the channel code `HN` are left out. All of them
  are noise, so a model could learn the instrument instead of the motion.

## The split

All recordings of one clock hour are in one split, 80/10/10. The hour is that of the origin time for
an earthquake and that of the start of the recording for noise. So all recordings of one earthquake
are in the same split, also when two catalogs gave it two ids. `StratifiedSplitter` draws the hours
and gives each split the same share of noise.

A few recordings of one station overlap across the end of an hour: 45 test and 59 validation
recordings share some seconds with a recording of another split *(measured)*.

**Test recordings are not independent of the training recordings.** The same stations are in every
split, and earthquakes repeat at nearly the same place. In a sample, about 28 % of the test
recordings had a training recording of the same station with a similar distance and a very similar
waveform. A model can use this most for the distance. The test split shows how well a model does on
new recordings of known stations, not on new stations or regions.

## Which arrivals to trust

Every split uses all arrival times. The `source` of the `p_arrival` and `s_arrival` annotations of a
record says who picked each one: `manual` (an analyst), `automatic` (the software of a seismic
network) or `autopicker` (the PhaseNet model of the authors). Filter on it to train or test on
fewer:

```python
def has_only_manual_arrivals(task):
    arrivals = [
        annotation
        for annotation in task.inputs[0].annotations
        if annotation.key in ("p_arrival", "s_arrival")
    ]
    return all(arrival.source == "manual" for arrival in arrivals)
```

Noise recordings have no arrivals, so this keeps them. Both arrivals are `manual` in 678,067
earthquake recordings (66 %) *(measured)*. A model that scores well on `autopicker` arrivals may
only have learned to copy PhaseNet.

## Known problems

- **The position of a window hints at the answer.** Times count from the start of the recording, and
  P arrives early in most recordings. A guess from only the start and the length of the window,
  without the signal, names the right waves in 75 % of the test windows. The most common answer is
  right in 27 % *(measured)*. A prompt that shows where the window lies in the recording gives this
  hint. The same guess places P within 1.0 s and S within 1.6 s in half of the test windows. We plan
  to count times from the start of the window in a later version.
- **Whole seconds.** 78 % of the P arrivals lie exactly on a whole second of the recording
  *(measured)*. A model can learn to round.
- **Noise and earthquakes differ in more than the motion.** In 17,009 noise recordings of STEAD, the
  three components are identical, and in no earthquake recording. More earthquake recordings than
  noise recordings hold almost no energy above about 26 Hz. This helps a model to rule out a wave in
  a noise window. The earthquake windows without an arrival do not have this problem.
- **Most of the noise is from two days.** 60 % of the noise recordings are from 15 and 16 January
  2018, and every split has some hours of both days *(measured)*.
- **Quiet windows.** At a far or noisy station an arrival can be too weak to see, and the label
  still says that it arrives.
- **Wrong labels.** At least 479 earthquake recordings hold a second earthquake that STEAD does not
  mark, and some noise recordings hold one too. So a window without an arrival can show one. 190
  distances differ by more than 10 km and 5 % from the value that the coordinates give. This dataset
  uses the labels as the parent states them.
