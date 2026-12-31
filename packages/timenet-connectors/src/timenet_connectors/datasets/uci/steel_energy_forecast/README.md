# uci/steel-energy-forecast

The electricity use of a steel company in South Korea in 2018, with forecasting tasks. The dataset card
describes the content.

## Data fixes

**The date of the rows at midnight.** The first row of the source has the label `01/01/2018 00:15`, so the
labels name the end of each 15 minutes. The last row of each day should then have the date of the next day.
The source gives it the date of the day that ends. For example, `01/01/2018 23:45` is followed by
`01/01/2018 00:00` and then by `02/01/2018 00:15`.

This affects 365 of the 35,040 rows, one per day. The values show that the order of the rows is right: a
midnight row differs from its two neighbors in the file by 1.3 kWh on average, and by 4.1 kWh from the two rows
around the midnight that its label names.

The connector moves the date of these rows to the next day. It keeps the order and all values. The original
labels are in the `date` column of `Steel_industry_data.csv` in the
[UCI archive](https://archive.ics.uci.edu/dataset/851/steel+industry+energy+consumption).
