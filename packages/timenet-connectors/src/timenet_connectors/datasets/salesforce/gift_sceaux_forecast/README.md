# Sceaux household electric power forecasting

The hourly mean active power of one house, from the `sceaux` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The original data is
[Individual Household Electric Power Consumption](https://doi.org/10.24432/C58K54), with one reading
per minute. The
[BuildingsBench script](https://github.com/NatLabRockies/BuildingsBench/blob/main/scripts/data_generation/download_and_process_buildingsbench.py)
computed the hourly means.

All 33,802 hours with at least one reading equal the hourly means of the original file, up to 32-bit
rounding.

## Data fixes

The connector sets 430 of the 34,223 values to missing. The times below are those of the original
file. The timestamp in GIFT-Eval Pretrain is one hour later, because it marks the end of the hour.

The replaced values are in the `sceaux` folder of GIFT-Eval Pretrain. The readings by minute are in the
original file.

### Interpolated hours

- **Reason:** The original file has no reading in these hours. BuildingsBench filled them with a straight
  line between the hours before and after.
- **Affected values:** 421 hours in 8 gaps. The longest gap has 119 hours, from 17 to 22 August 2010.
- **Example:** From 01:00 on 28 April 2007 to 14:00 on 30 April 2007, each value is 0.014 kW below the
  one before.

### Copied hours at the start of summer time

- **Reason:** French clocks skip 02:00 to 03:00 on the last Sunday in March. The original file has
  readings for this hour, but in all seven columns they repeat the next hour, except for one minute.
- **Affected values:** 4 hours, on 25 March 2007, 30 March 2008, 29 March 2009 and 28 March 2010.

### Repeated reading on 6 October 2008

- **Reason:** From 10:09 to 16:48, the original file repeats one reading in all seven columns, also in
  the voltage, which otherwise changes from minute to minute. No other reading in the file is repeated
  for more than three minutes.
- **Affected values:** 5 hours, from 11:00 to 16:00, all 0.36 kW. The hours that start at 10:00 and 16:00
  also hold other readings and are kept.
