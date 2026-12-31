# Australian electricity demand forecasting

This connector converts the `australian_electricity_demand` source of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The data comes from the
[Monash archive](https://zenodo.org/records/4659727), which took it from the raw files of the R package
[tsibbledata](https://github.com/tidyverts/tsibbledata/tree/main/data-raw/vic_elec).

## Data fixes

**Faulty demand of Tasmania in March 2005.** The connector replaces 27 of the 230,400 values of item `T5` with
missing values.

- Reason: the source subtracts the load of large industrial users from the total demand. At these steps the
  total is about 540 to 610 MW too low, while the industrial load stays the same. The result is negative at 22
  steps. The other 5 steps, with 2 to 57 MW, lie between negative ones on 1 March.
- Affected steps: 1 March 2005 from 00:00 to 10:30 (22 values), 15 March at 13:30 (1 value), and 17 March from
  09:00 to 10:30 (4 values).
- Example: on 1 March the demand goes from 367 MW at 23:30 the evening before to -221 MW at 00:00, and from
  -1 MW at 10:30 to 542 MW at 11:00.
- Original content: item `T5` in the source folder of GIFT-Eval Pretrain, and
  `data-raw/vic_elec/TAS2015/demand.csv` in tsibbledata, which also has the industrial load.
