# Australian livestock slaughter forecasting

This connector converts the table `aus_livestock` of the R package tsibbledata, from the Australian Bureau of
Statistics, into forecasting tasks.

## Data fixes

- **Zeros at the end of the series of the two territories (2,714 rows in 11 series).** The bureau writes 0 for
  every month after a certain month until the end of the table. These zeros are not monthly counts:
  - In the Northern Territory, the numbers of calves, bulls and cows end in June 2007, and those of pigs in
    April 2007. The bureau's
    [description of the collection](https://www.abs.gov.au/AUSSTATS/abs@.nsf/DOSSbyTopic/4C142A777B490458CA256BD00026EC55)
    says that it collects data for the territory, but does not publish them. The sheep of this territory
    are 0 from December 1976 on.
  - In the Australian Capital Territory, bulls, bullocks and steers are 0 from August 1993 on, although the
    number of all cattle is not 0 until July 1996. All other animals are 0 from July 1996 on. The same
    description says that the territory has no abattoirs.

  Each of these series ends at its last month with a number above 0. For example, the pigs of the Northern Territory
  have 400 animals in April 2007 and 0 in each of the 140 months after it.

The original table is `tsibbledata/aus_livestock.csv` in
[Rdatasets](https://github.com/vincentarelbundock/Rdatasets/tree/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/tsibbledata).
