# IDEAL household electricity

The connector reads the `ideal` folder of GIFT-Eval Pretrain. The values come from the
[IDEAL Household Energy Dataset](https://doi.org/10.7488/ds/2836), which has readings of the mains
electricity for each second. [BuildingsBench](https://github.com/NREL/BuildingsBench/blob/main/scripts/data_generation/download_and_process_buildingsbench.py)
turned them into hourly means.

The authors also publish hourly means, rounded down to whole watts. All 1,196,432 hours that have a
reading were compared with them, and 99.99% agree within that rounding. For six homes, the means of
the readings per second were computed as well. They are equal to the release in all 37,107 hours.

## Data fixes

The original content is in the `ideal` folder of
[Salesforce/GiftEvalPretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain/tree/6830b624de7ed2b3d3e5b85bb6959d81dcc5d874/ideal).

### Set 58,821 filled hours to missing

The IDEAL dataset has no reading for 58,821 of the 1,255,253 hours, in all 217 homes. BuildingsBench
filled these gaps by linear interpolation, and used 0 beyond 168 hours from the nearest reading. For
example, `home97` has no reading for 616 hours from 2017-08-07 07:00 UTC. The source holds straight
lines in the first and last 168 of these hours, and zeros in the 280 hours between them.

The connector sets these hours to missing. `gaps.json.xz` lists them per home, as ranges of steps.
`generate_gaps.py` made this list from the folder `hourly_readings` in `auxiliarydata.zip` of the IDEAL
dataset, which has no row for an hour without readings.

### Move the start of 217 series one hour back

BuildingsBench labels each mean with the end of its hour. The `start` of a series in the source is
therefore the end of its first hour. For example, `home241` starts at 10:00 in the source, but its first
value is the mean of the readings from 09:12 to 10:00 UTC on 2017-11-07. The `start` in the metadata of
each Record is the beginning of the first hour.
