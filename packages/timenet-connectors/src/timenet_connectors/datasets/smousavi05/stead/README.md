# STEAD: the decisions of this connector, and the known problems of the release

STEAD (Mousavi et al. 2019) holds one-minute seismograms of local earthquakes and of seismic noise.
This document states what the connector builds, what it leaves out, and what to know before you
train or test on the labels. The dataset has no tasks and no split. `timenet/stead-tasks` adds both.

*(measured)* marks a number that comes from the release files, not from the paper or the STEAD
README.

## What a build holds

| | count |
| --- | --- |
| records, one per trace | 1,265,657 |
| earthquake traces | 1,030,231, with 441,705 earthquake ids |
| noise traces | 235,426 |

The `trace_category` annotation of a record states which kind it is: `earthquake_local` or `noise`.
Only earthquake traces have annotations for the arrivals, the coda end, the magnitude, the distance,
the depth and the earthquake id.

All counts are *(measured)*. The conversion needs about 13 GB of memory, because every record stays
in memory until it is written.

## Decisions

### The files come from SeisBench

The connector uses the backup server of SeisBench. These are the places that offer STEAD, as of
December 2026:

| source | files | caveats |
| --- | --- | --- |
| **[SeisBench, backup server](https://seisbench.gfz.de/mirror/datasets/stead/)** (used) | a table and a 91 GB waveform file | A converted copy, see below. SeisBench says that it is usually slower than the main server. |
| [SeisBench, main server](https://hifis-storage.desy.de/Helmholtz/HelmholtzAI/SeisBench/datasets/stead/) | the same files | As of 2026-12-31, it did not answer. |
| [Google Drive of the authors](https://github.com/smousavi05/STEAD), one file | an 85 GB zip | Drive can refuse large files to a download without a login ("Quota exceeded"). The zip has wrong sizes inside, so Python's `zipfile` cannot open it. |
| [Google Drive of the authors](https://github.com/smousavi05/STEAD), six files | zips of 14 to 16 GB | Drive can refuse them in the same way. A build would have to merge them. |
| [Kaggle](https://www.kaggle.com/datasets/isevilla/stanford-earthquake-dataset-stead) | the table and an 85 GB zip of the waveforms | Uploaded by a third party. The waveform file has the size and the CRC-32 checksum of the authors' file. |

The links in the STEAD README go through a link shortener that blocks scripts. A script needs the
address of the Drive file itself.

For all 1,265,657 traces, the metadata matches the authors' `merge.csv` *(measured)*, except for one
lost network code (see "What is left out") and the rounding of some coordinates and travel times.
The waveforms of the 16 noise traces that we compared match too. SeisBench stores the components in
the order Z, N, E. The original order is E, N, Z.

### No tasks and no split

The STEAD paper names uses for the data, such as the detection of earthquakes and the picking of
arrivals, but it defines no tasks. The labels are annotations of the records, so that a derived
dataset can choose its own questions.

STEAD defines no split either. The `split` column is an addition of SeisBench: `test` is the list of
test traces that the authors published with a later model, EQTransformer, and `dev` is every 18th
other trace *(measured)*. The connector leaves the column out. 75 % of its earthquake test traces
show an earthquake that also has traces in `train` *(measured)*.

To test on new earthquakes, a split by the `earthquake_id` annotation is not enough. STEAD merges
several catalogs, so one earthquake can have two ids. More than 2,000 pairs of traces have different
ids, but come from the same station with P arrivals at most 1 s apart *(measured)*: they show the
same ground motion. Also keep together the ids with nearly the same origin time and place. The
reverse is rare: 77 ids cover events more than one minute apart *(measured)*.

Noise needs a split too. 41,246 noise traces (17.5 %) share 18 s of samples with another noise trace
of the same station *(measured)*, so keep the noise traces of one station together. A split by date
does not work: 45 % of the noise traces are from 15 and 16 January 2018, and 0.1 % of the earthquake
traces *(measured)*.

### Who picked an arrival

The `source` of each `p_arrival` and `s_arrival` annotation is the status that the release states:

| source | picked by | P *(measured)* | S *(measured)* |
| --- | --- | --- | --- |
| `manual` | an analyst | 74.4 % | 67.0 % |
| `autopicker` | the authors' PhaseNet model | 23.8 % | 32.4 % |
| `automatic` | the software of a seismic network | 1.8 % | 0.6 % |

The `weight` in the occurrence metadata is the release's number between 0 and 1 for the quality of
the pick. For `autopicker`, a higher weight is a more certain pick. For the other two, the release
does not say what the number means, and 17,611 of their P weights and 74,892 of their S weights are
exactly 0 *(measured)*.

### Do not use the coda end as a label

An algorithm that follows the envelope of the signal computed the coda ends. 19.1 % of them are
exactly sample 3199, 5900, 3100 or 5999 *(measured)*, which look like limits where the algorithm
stopped. In 400 sampled traces with the value 5900, the motion just before that sample is still
about 11 times as strong as the noise before the P arrival *(measured)*.

The paper defines the coda end as the point where "the noise takes over". The other 80.9 % often
come earlier: in 2,000 sampled traces, the motion in the 2 s before the coda end is more than 3
times as strong as the noise before the P arrival in 61 % *(measured)*.

The `coda_end` annotation keeps the value of the release.

### The magnitude has a scale

The magnitudes use 24 scales *(measured)*, such as `ml` (local) and `md` (duration). The
`magnitude_scale` annotation states the scale. 17 traces state none and do not have this annotation.
The samples are in counts, and the release does not hold the instrument responses.

### Noise with three identical components is marked

In 17,009 noise traces (7.2 %) the three components hold the same samples, and in no earthquake
trace *(measured)*. The STEAD README says why: these stations have a single channel, and the authors
copied the vertical component to the horizontal ones. It also says that this affects fewer than 4 %
of the noise traces. The connector compares the samples and gives each of these traces the
annotation `identical_components`, so that you can leave them out. The station is not enough to find
them: 54 of the 94 stations also have noise traces with three different components *(measured)*. In
106 more noise traces without a constant component, all of the station `LTC.NC`, only N repeats Z
*(measured)*. They do not have the annotation.

### What is left out

- **The distance in degrees.** It repeats the distance in km.
- **The network code `NA`.** The SeisBench table lost this code, so the 44 traces of `SABA.NA` and
  `SMRT.NA` have no `network_code` annotation. Their `trace_name` states it.

## Data fixes

The connector drops two kinds of values because they are wrong. The original values are in the
`metadata.csv` of the SeisBench copy, in the row whose `trace_name_original` is the `trace_name` in
the metadata of the record.

- **All back azimuths** (`path_back_azimuth_deg`), in 1,030,231 earthquake traces. They are not
  reliable, and you can compute them from the coordinates in the record metadata. The STEAD README
  says that some values are misplaced, and advises to compute them again.

  91,190 values (8.9 %) differ by more than 5° from the value that the coordinates give
  *(measured)*. 88,109 of them point the opposite way, from the earthquake to the station. For
  example, `109C.TA_20060723155859_EV` states 159.3°, and its coordinates give 339.3°. Nearly all of
  these belong to earthquakes with a numeric id. They probably come from the bulletin of the ISC,
  whose [format](http://www.isc.ac.uk/standards/isf/) states the direction from the earthquake to the
  station. The other 3,081 values fit neither direction.

  With ObsPy, `gps2dist_azimuth(source_lat, source_lon, station_lat, station_lon)[2]` gives the back
  azimuth.
- **One coda end** (`trace_coda_end_sample`), in 1 trace. `TRF.AK_20150225093858_EV` states sample
  6000, and its last sample is 5999.

## Known problems of the release

- **Noise is easy to tell from earthquakes for the wrong reasons.** The paper describes a
  de-signaling step for the noise only. All 59,461 traces with the channel code `HN`
  (accelerometers) are noise *(measured)*. So are all traces with identical components, see above.
  Do not show a model the start time or the station: only earthquake traces start at a fraction of a
  second, and 99 % of them do *(measured)*.
- **The frequencies above about 20 Hz show the category too.** In 4,000 sampled traces, 29 % of the
  earthquake traces hold almost no energy from 26 to 40 Hz, but only 3 % of the noise traces. For
  the channel code `BH` it is nearly all earthquake traces and 17 % of the noise traces
  *(measured)*. To compare the two fairly, filter both to the same lower band.
- **So does the first sample.** Many traces fade in from exactly 0 and fade out to 0. In 3,000
  sampled traces of each category, 84 % of the earthquake traces and 45 % of the noise traces do
  *(measured)*. Cut the first and the last 3 s of both.
- **The P arrival is easy to guess.** 78 % of the P arrivals lie exactly 4, 5, 6, 7, 8, 9 or 10 s
  after the start of the trace. For the `manual` and `automatic` picks it is 100 % *(measured)*. Cut
  each trace at a random position before you train or test a model that picks arrivals.
- **Second earthquakes.** In 479 traces, the P arrival of another STEAD earthquake at the same
  station lies inside the trace, and the trace does not mark it *(measured)*. We counted a pair only
  if both the origin times and the P arrivals are more than 10 s apart, because one earthquake can
  have two ids. This list is not complete: only one of these traces is also among the 149 of the
  study under "Wrong labels" *(measured)*.
- **Recordings that are in the release twice.** More than 19,000 pairs of traces have the same
  station and the same `earthquake_id`, with P arrivals at most 1 s apart *(measured)*. Most show
  the same recording, cut at another start time. A split by id keeps them together, but they count
  twice.
- **Wrong distances.** 190 distances differ by more than 10 km and 5 % from the value that the
  coordinates give *(measured)*. In four of them the station coordinates are wrong instead: 67
  traces of `B081.PB`, `S44A.N4` and `S39B.N4` state a position that is 2 to 4 degrees off
  *(measured)*.
- **Depths and uncertainties of 0 km.** The depth is exactly 0 in 15,936 earthquake traces,
  `source_horizontal_uncertainty_km` in 119,740 and `source_depth_uncertainty_km` in 12,724
  *(measured)*. Most of these zeros probably mean that the catalog did not determine a value.
  Another 6,896 depths are negative, down to -3.49 km *(measured)*: these earthquakes lie above sea
  level.
- **More than one magnitude for an earthquake.** 8,321 earthquake ids have traces with different
  magnitudes on the same scale. The difference is above 0.3 for 297 ids with 1,382 traces
  *(measured)*.
- **S arrivals that do not fit the distance.** The distance divided by the time from P to S is about
  8 km/s in most traces, and above 15 km/s in 1,612 *(measured)*. Of these, 943 come from the
  stations `GDXB.NC`, `AAM1.ZQ`, `AAM2.ZQ`, `AAM3.ZQ` and `AAM4.ZQ`.
- **Dead components.** At least one component is constant in 3,901 noise traces and 782 earthquake
  traces *(measured)*.
- **Wrong labels.** The authors estimate that less than 1 % of the traces have a wrong arrival, no
  earthquake, or a second earthquake. Aguilar Suarez and Beroza (arXiv:2511.09805) list the traces
  where they found an unlabelled earthquake: 149 earthquake traces and 194 noise traces. They call
  their numbers a lower bound. By the arrival times, nine noise traces contain the P arrival of a
  STEAD earthquake at the same station. In at least three, the earthquake is clearly visible
  *(measured)*: `CWC.CI_20180115052900_NO`, `BEL.CI_20180115043836_NO` and
  `RED.AV_20180115091218_NO`.
- **Order of the signal-to-noise ratios.** `trace_snr_db` in the record metadata lists three values
  without names. They fit the components in the order E, N, Z *(measured)*.
