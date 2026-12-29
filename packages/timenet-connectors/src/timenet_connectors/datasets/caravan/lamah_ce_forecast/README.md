# LamaH-CE daily river discharge forecasting

## Data fixes

- **The day 2018-01-01 is left out for 847 gauges.** The daily files of LamaH-CE end on 2017-12-31. Caravan shifts the
  hourly values by one hour to local time before it averages them, so the last hour falls on the next day. Its value is
  therefore not a daily mean. For example, `lamah_205898` has 7.61 mm/day on 2018-01-01. The value is still in
  `timeseries/csv/lamah` of the [Caravan archive](https://zenodo.org/records/15530022), and the hourly source is in
  [LamaH-CE](https://doi.org/10.5281/zenodo.5153305).
