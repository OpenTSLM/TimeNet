# STEAD: the decisions of this connector, and the known problems of the release

STEAD (Mousavi et al. 2019) holds one-minute seismograms of local earthquakes and of seismic noise.
This document states what the connector builds, what it leaves out, and what to know before you
train or test on the labels.

*(measured)* marks a number that comes from the release files, not from the paper or the STEAD README.

## What a build holds

| | count |
| --- | --- |
| records, one per trace | 1,265,657 |
| earthquake traces | 1,030,231, of 441,705 earthquakes |
| noise traces | 235,426 |
| `ClassificationTask`: earthquake or noise | 1,265,657 |
| `TemporalLocalizationTask`: P arrival, S arrival, coda end | 1,030,231 |
| `ScalarPredictionTask`: magnitude | 1,030,214 |

All counts are *(measured)*. The conversion needs about 13 GB of memory, because every record stays
in memory until it is written.

## Decisions

### The files come from SeisBench

The links in the STEAD README did not work when this connector was written. SeisBench publishes the
same data as one table and one waveform file, without a login. For all 1,265,657 traces, the 14
metadata columns that we compared match a copy of the original `merge.csv` *(measured)*. The
waveforms of the 16 noise traces that we compared match too. SeisBench stores the components in the
order Z, N, E. The original order is E, N, Z.

### No split

STEAD defines no split. The `split` column is an addition of SeisBench: `test` is the list of test
traces that the authors published with a later model, EQTransformer, and `dev` is every 18th other
trace *(measured)*. The connector leaves the column out. 75 % of its earthquake test traces show an
earthquake that also has traces in `train` *(measured)*. To test on new earthquakes, split by the
`earthquake_id` annotation.

### Who picked an arrival

The `source` of each `p_arrival` and `s_arrival` annotation is the status that the release states:

| source | picked by | P *(measured)* | S *(measured)* |
| --- | --- | --- | --- |
| `manual` | an analyst | 74.4 % | 67.0 % |
| `autopicker` | the authors' PhaseNet model | 23.8 % | 32.4 % |
| `automatic` | the software of a seismic network | 1.8 % | 0.6 % |

The `weight` in the occurrence metadata is the release's measure of the uncertainty of the pick, from
0 to 1. The `coda_end` comes from an algorithm that follows the envelope of the signal.

### The magnitude comes with its scale

The magnitudes use 24 scales *(measured)*, such as `ml` (local) and `md` (duration), so the
magnitude task gives the scale as input. 17 traces state no scale and have no magnitude task. The
samples are raw counts, and the release does not hold the instrument responses.

### What is left out

- **Back azimuth.** The STEAD README says that some values are misplaced. 8.9 % differ by more than 5°
  from the value that the coordinates give *(measured)*. The coordinates are in the record metadata.
- **One coda end.** `TRF.AK_20150225093858_EV` states sample 6000, and its last sample is 5999. Its
  localization task asks for the P arrival and the S arrival only.

## Known problems of the release

- **Noise is easy to tell from earthquakes for the wrong reasons.** The paper describes a de-signaling
  step for the noise only. All 59,461 traces with the channel code `HN` (accelerometers) are noise. In
  17,009 noise traces (7.2 %) the three components are identical, and in no earthquake trace. All of
  these numbers are *(measured)*. The STEAD README says that fewer than 4 % are identical.
- **The P arrival is easy to guess.** By design, a trace starts 5 to 10 s before the P arrival. This is
  true for 82 % of the traces *(measured)*.
- **Dead components.** At least one component is constant in 3,901 noise traces and 782 earthquake
  traces *(measured)*.
- **Wrong labels.** The authors estimate that less than 1 % of the traces have a wrong arrival, no
  earthquake, or a second earthquake. Aguilar Suarez and Beroza (arXiv:2511.09805) list the traces
  where they found an unlabelled earthquake: 149 earthquake traces and about 200 noise traces.
