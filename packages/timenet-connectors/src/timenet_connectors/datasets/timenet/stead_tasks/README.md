# STEAD Tasks: TimeNet's own tasks on the seismograms of STEAD

`timenet/stead-tasks` asks seven types of questions about the recordings of `smousavi05/stead` and
adds a split. The parent holds the recordings and the labels of STEAD, without tasks and without a
split. Everything that this dataset adds is a choice of TimeNet, not of STEAD or its authors. This
document states each choice and what to know before you use the tasks.

The dataset stores no samples: a written release reads its signals from the parent. A build needs
the parent release in the same registry.

*(measured)* marks a number that comes from the files of STEAD and the rules of this connector. The
README of the parent explains the known problems of STEAD itself.

## What a build holds

| | train | validation | test | all |
| --- | --- | --- | --- | --- |
| earthquake recordings | 824,186 | 103,022 | 103,023 | 1,030,231 |
| noise recordings | 127,169 | 15,895 | 15,896 | 158,960 |
| `earthquake_detection` | 951,355 | 118,917 | 118,919 | 1,189,191 |
| `windowed_arriving_waves` | 3,025,256 | 378,252 | 378,697 | 3,782,205 |
| `windowed_arrival_time` | 1,648,228 | 206,018 | 206,022 | 2,060,268 |
| `both_arrival_times` | 824,186 | 103,022 | 103,023 | 1,030,231 |
| `magnitude` | 824,169 | 103,022 | 103,023 | 1,030,214 |
| `distance` | 824,186 | 103,022 | 103,023 | 1,030,231 |
| `depth` | 245,229 | 30,433 | 30,164 | 305,826 |

These are 10,428,166 tasks. All counts are *(measured)*. A build holds every record in memory and
needs at least 30 GB.

## The seven question types

The tasks are mainly meant to train a model. The other splits check how well it learned. The
questions follow uses of STEAD that its paper or later papers describe, but none of them copies a
benchmark, so results do not compare with published ones.

| `question_type` | the model sees | design | related work |
| --- | --- | --- | --- |
| `earthquake_detection` | the recording without its first and last 3 s | Earthquake or noise? Noise that the instrument gives away is left out. | The STEAD paper names detection as a use. [EQTransformer][eqt] detects earthquakes in whole recordings, [pick-benchmark][pick] in windows of 30 s (its task 1), [Blanco et al.][blanco] with a language model. |
| `windowed_arriving_waves` | a window of 5 to 15 s | P, S, both or none | pick-benchmark, task 2: P or S, in windows of 10 s that hold an arrival |
| `windowed_arrival_time` | a window of 5 to 15 s | One wave for each question, at a random position in the window | pick-benchmark, task 3: the same windows of 10 s |
| `both_arrival_times` | the whole recording | P and S in one answer | The STEAD paper names the picking of arrivals as a use. EQTransformer picks both. |
| `magnitude` | the whole recording and the magnitude scale | All 24 scales of STEAD | [Mousavi and Beroza, magnitude][magnitude]: the scales `ml` and `md`, from strong signals within 1 degree |
| `distance` | the whole recording | The distance from the station to the epicenter in km | [Mousavi and Beroza, location][location] |
| `depth` | the whole recording and the distance | Only if the distance is at most twice the depth | Mousavi and Beroza, location: they compute the depth from the distance and the estimated path of the P wave. |

Each task has its type as the `question_type` annotation. A prompt does not show it. Use it to
select tasks:

```python
def has_question_type(task, question_type):
    return any(
        annotation.key == "question_type" and annotation.value == question_type
        for annotation in task.annotations
    )
```

Two questions from other papers are left out:

- **When did the earthquake begin?** Blanco et al. give the model the arrival times of P and S for
  this question. Then the answer is nearly a calculation: P travels for about 1.35 times the time
  between P and S. This rule alone has a mean error of 0.6 s on all earthquake recordings
  *(measured)*.
- **From which direction did the waves come?** (back azimuth; Mousavi and Beroza,
  [SeisMoLLM][mollm]). It needs to know how the horizontal components are oriented, and STEAD does
  not say so. Mousavi and Beroza use only stations with a known orientation.

### Is it an earthquake or noise?

A `ClassificationTask` with the labels `earthquake` and `noise`. 87 % of the recordings show an
earthquake *(measured)*. The connector removes three signs that would give noise away without a look
at the motion:

- **Accelerometers.** All 59,461 recordings with the channel code `HN` are noise.
- **Copied components.** In 17,009 recordings the three components hold the same samples, and all of
  them are noise. The parent marks them with `identical_components`.
- **Fades.** More earthquake recordings than noise recordings fade in from exactly 0, and the fades
  have different lengths. This task does not show the first and the last 3 s.

Two signs remain:

- **High frequencies.** 29 % of the earthquake recordings hold almost no energy from 26 to 40 Hz,
  but only 3 % of the noise recordings. Filter all recordings to a lower band if this matters to
  you.
- **Flat components.** In 3,849 noise recordings (2.4 %) two of the three components are 0
  throughout, but only in 236 earthquake recordings (0.02 %) *(measured)*.

Always answering "earthquake" is right for 87 % of the recordings, so accuracy says little here.
Report the Matthews correlation coefficient (MCC), which is 0 for such a model. For training, you
can sample both labels equally.

### Which waves arrive in this window?

A `ClassificationTask` with the labels `P` and `S`. A window can have both, one or none.

- **Earthquakes.** A recording gives one window for each answer that it can give. If S arrives less
  than a second after P, for example, no window holds only one of them. All windows of a recording
  have the same length, so the length does not hint at the answer. The length is one of those that
  give the most answers.
- **No arrival.** About half of these windows come from noise recordings and half from earthquakes.
  So "no arrival" does not mean "no earthquake", and a window can show strong motion without an
  arrival. The earthquake windows lie up to 5 s after S (94 %), between P and S (5 %) or before P (1
  %) *(measured)*, because P arrives too early in most recordings for a window before it. Only half
  of the earthquake recordings, picked by a hash, give such a window. Otherwise 35 % of all windows
  would have no arrival, not 26 %.
- **Noise.** Each noise recording gives three windows that do not overlap. Their lengths follow
  those of the earthquake windows.

| answer | share of the windows *(measured)* |
| --- | --- |
| P | 23.7 % |
| S | 25.0 % |
| P and S | 25.1 % |
| none, in an earthquake recording | 13.6 % |
| none, in a noise recording | 12.6 % |

### When does the P or the S wave arrive?

A `TemporalLocalizationTask` for each arrival, in a window that holds it at a random position. The
mode is `SPARSE`, because some recordings hold a second earthquake that STEAD does not mark. The
time counts from the start of the recording, not of the window, and the prompt says so. 194 arrivals
in the first 2 s of a recording have no task, because no window can hold them *(measured)*.

### When do both waves arrive?

A `TemporalLocalizationTask` on the whole recording, with the `p_arrival` and `s_arrival`
annotations of the parent as the answer. The mode is `SPARSE` for the same reason. The position of P
is easy to guess here, see "Whole seconds" below. `windowed_arrival_time` does not have this problem
to the same degree, because P lies at a random position in its window.

### How strong is the earthquake?

A `ScalarPredictionTask` on the whole recording. The task gives the magnitude scale, because the
magnitudes of one earthquake differ between scales. 17 recordings state no scale and have no such
task.

### How far away is the earthquake?

A `ScalarPredictionTask` on the whole recording. The answer is the distance from the epicenter in
km.

### How deep is the earthquake?

A `ScalarPredictionTask` on the whole recording. The task gives the distance, as an annotation. The
time between P and S shows how far the waves travelled. This path and the distance along the surface
are two sides of a triangle, and the depth is the third.

This only works near the epicenter. Further away, the depth hardly changes the length of the path.
So the task exists only where the distance is at most 2.0 times the depth. This rule also leaves out
the 15,936 depths of exactly 0, which mostly mean that the catalog states none, and the 6,896 depths
above sea level *(measured)*.

- **The rule itself hints at the answer.** It uses the depth, so the distance alone narrows the
  answer: the depth is at least half of it. The typical error of a guess is 9.2 km without any
  input, 3.3 km with the distance, and 1.7 km with the distance and the time between P and S
  *(measured)*. Compare a score with the 3.3 km.
- **The task is hard near the limit.** In the 81,254 recordings where the distance is 1.5 to 2 times
  the depth, the time between P and S lowers the typical error only from 38 % to 36 % *(measured)*.
- **The labels are uncertain.** Seismic networks determine depths in different ways. Mousavi and
  Beroza did not train on them for this reason.

## Choices for all windows

- **Length.** 5 to 15 whole seconds.
- **Arrivals.** The arrival that a question asks for is at least 0.5 s from both edges, so that the
  window shows it clearly. In "Which waves arrive?" this holds for P and S. In "When does P
  arrive?", S can be closer to an edge, and the other way round.
- **No window shows the first and last 1.5 s of an earthquake recording, or 3 s of a noise
  recording.** Many recordings fade in from exactly 0 and out again. In earthquake recordings the
  fade is over after about 1.25 s, in noise recordings after 2.5 to 3 s. A window that starts early
  mostly holds only P, and a long fade shows noise, so the fade would give the answer away. The
  tasks on whole recordings are only about earthquakes, so they show the fades.
- **Reproducible.** Each length and each start comes from a BLAKE2 hash of the `trace_name`. Every
  build gives the same windows.

## The split

All recordings of one clock hour are in one split, 80/10/10. The hour is that of the origin time for
an earthquake and that of the start of the recording for noise. So all recordings of one earthquake
are in the same split, also when two catalogs gave it two ids. Each split has the same share of
noise.

`splits.json.xz` stores the split of each hour, and a build only reads it. So the split stays the
same if recordings are left out later or a library changes. We ran `generate_splits.py` once to make
the file with `StratifiedSplitter`. A build stops if the file does not name exactly the hours of the
recordings.

A few recordings of one station overlap across the end of an hour: 47 test and 46 validation
recordings share some seconds with a recording of another split *(measured)*.

**Test recordings are not independent of the training recordings.** The same stations are in every
split, and earthquakes repeat at nearly the same place. In a sample, about 28 % of the test
recordings had a training recording of the same station with a similar distance and a very similar
waveform. A model can use this most for the distance. The test split shows how well a model does on
new recordings of known stations, not on new stations or regions.

### Other splits of STEAD

STEAD defines no split. These are the splits that other work uses:

| split | train / validation / test | pros | cons |
| --- | --- | --- | --- |
| **this dataset** | 80 / 10 / 10, by the hour in which the earthquake began | All recordings of an earthquake are in one split. Every split has nearly all years. | The same stations are in every split. An aftershock can be in another split than its main shock. No published results to compare with. |
| [EQTransformer][eqt] | 85 / 5 / 10, random | The authors published the list of test recordings. | Recordings of one earthquake are in training and test. |
| [SeisBench][seisbench], used by [pick-benchmark][pick] | 85 / 5 / 10, with the test list of EQTransformer | Part of the SeisBench download, and the most common choice, so results compare best | 75 % of the earthquake recordings in test show an earthquake that is also in training *(measured)*. |
| [Mousavi and Beroza, magnitude][magnitude] | 70 / 10 / 20 of subsets with 60,000 to 140,000 recordings | Separate subsets show the effect of the region and the station. | Only strong signals within 1 degree. The paper does not say how it assigns recordings. |
| [Mousavi and Beroza, location][location] | 80 / 20 of about 150,000 recordings | Only stations with a known orientation | Only strong signals within 110 km. The paper names no validation part and does not say how it assigns recordings. |
| [SeisMoLLM][mollm] | 80 / 10 / 10 | All earthquake recordings, or for the magnitude all with the scale `ml` | No noise. The paper does not say how it assigns recordings. |
| [Blanco et al.][blanco] | 80 / 10 / 10 of 200,000 recordings for each question | Balanced by magnitude, distance and signal-to-noise ratio, so rare cases have more weight | Rare cases are overrepresented, so an average score does not describe STEAD as a whole. The paper does not say if recordings of one earthquake stay together. |

A random split has the problem of the SeisBench split whatever its shares are: in a random 80/10/10
split, 74 % of the earthquake recordings in test show an earthquake that is also in training
*(measured)*. A model can then recognize the earthquake instead of measuring it.

To compare a model with published results, use the test list of EQTransformer. The parent names each
recording by its STEAD `trace_name`, so you can select it.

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
  without the signal, names the right waves in 74 % of the test windows. The most common answer is
  right in 26 % *(measured)*. A prompt that shows where the window lies in the recording gives this
  hint. The same guess places P within 1.0 s and S within 1.6 s in half of the test windows. We plan
  to count times from the start of the window in a later version.
- **Whole seconds.** 78 % of the P arrivals lie exactly on a whole second of the recording
  *(measured)*, at 4 to 10 s. A model can learn to round, most easily in `both_arrival_times`.
  Blanco et al. report slight overfitting of P at 4 to 10 s, and this is the likely cause.
- **Noise and earthquakes differ in more than the motion.** More earthquake recordings than noise
  recordings hold almost no energy above about 26 Hz. This helps a model to detect an earthquake,
  and to rule out a wave in a noise window. The earthquake windows without an arrival do not have
  this problem.
- **Most of the noise is from two days.** 67 % of the noise recordings are from 15 and 16 January
  2018, and every split has some hours of both days *(measured)*.
- **Quiet windows.** At a far or noisy station an arrival can be too weak to see, and the label
  still says that it arrives.
- **Wrong labels.** At least 479 earthquake recordings hold a second earthquake that STEAD does not
  mark *(measured)*. [Aguilar Suarez and Beroza][errors] found an earthquake in 194 noise recordings
  of STEAD. So a window without an arrival can show one, and the answer "noise" can be wrong. 190
  distances differ by more than 10 km and 5 % from the value that the coordinates give. This dataset
  uses the labels as the parent states them.

[eqt]: https://doi.org/10.1038/s41467-020-17591-w
[pick]: https://arxiv.org/abs/2110.13671
[seisbench]: https://arxiv.org/abs/2111.00786
[magnitude]: https://arxiv.org/abs/1911.05975
[location]: https://arxiv.org/abs/1912.01144
[mollm]: https://arxiv.org/abs/2502.19960
[blanco]: https://arxiv.org/abs/2612.08456
[errors]: https://arxiv.org/abs/2511.09805
