# Borealis household electric power forecasting

The connector reads the `borealis` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The values are the
hourly means that [BuildingsBench](https://github.com/NREL/BuildingsBench) made from the
[6-second load measurement dataset](https://doi.org/10.5683/SP2/R4SVBF).

## Data fixes

### Hours without a reading

BuildingsBench fills hours without a reading. It draws a straight line between the neighbors, for up to
168 hours from each side of a gap, and writes 0 in the middle of a longer gap. At the start of a series it
repeats the first value. These values look like measurements, but nobody measured them.

The connector sets 3,372 of the 83,269 values to missing, in 141 gaps across all 15 homes. 3,170 of them
are interpolated or repeated, and 202 are zeros. All 202 zeros belong to `home4`.

Example: `home4` has no reading in the 538 hours from 2011-03-14 10:00 to 2011-04-05 19:00. The source
holds a line for the first 168 and the last 168 of these hours, and zeros between them.

`missing_hours.csv` lists the gaps. `first_step` counts the hours from the start of the series, and
`steps` is the length of the gap. The list comes from the original 6-second files: an hour is in it if
the files have no reading in that hour. BuildingsBench drops the first row of each file, so two hours
whose only reading is that row are also in the list.

The filled values are in the pinned revision of GIFT-Eval Pretrain. The original readings are in the
[Borealis repository](https://doi.org/10.5683/SP2/R4SVBF).
