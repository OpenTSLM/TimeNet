# OpenMHC-XS (minute-level days)

`openmhc/openmhc-xs-daily` holds the minute-level days of OpenMHC-XS, the 593-participant
development subset of [OpenMHC](../openmhc_daily/README.md). OpenMHC-XS has the full release's
layout, channels and encoding, so its connector is OpenMHC's: everything in the
[`openmhc/openmhc-daily` README](../openmhc_daily/README.md) applies here. Only these differ:

| | OpenMHC-XS | OpenMHC |
| --- | --- | --- |
| Participants | 593 | 11,894 |
| Marker `version` | `xs` | `full` |
| Split file | `splits/sharable_users_seed42_2026_xs.json` | `splits/sharable_users_seed42_2026.json` |
| Dataverse DOI | [10.7910/DVN/RIKSK4](https://doi.org/10.7910/DVN/RIKSK4) | [10.7910/DVN/XNBITM](https://doi.org/10.7910/DVN/XNBITM) |

OpenMHC-XS has its own DOI and its own download, so it is a dataset of its own rather than a
child of `openmhc/openmhc-daily`: building it does not need the full release. One research use
agreement covers both releases, and its rules on sharing a build apply here too. The two releases
currently share one revision, `2026-11-01T16:55:53.793587Z`.

Install the release (the OpenMHC repository's `DATASET.md` shows how) and build it from the
release root:

```bash
OPENMHC_DATA_DIR=/path/to/data-xs timenet-build build openmhc/openmhc-xs-daily
```

A build of release `2026-11-01T16:55:53.793587Z` has 6,298 Records covering the 136,978 days of the
593 participants, and takes about 450 MB in a local registry. A Record spans about 22 days on average.
