# Panama electricity load forecasting (ELF)

The hourly national electricity load of Panama, from the `elf` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The original data is
[Short-term electricity load forecasting (Panama case study)](https://doi.org/10.17632/byx7sztj59.1) by
Ernesto Aguilar Madrid.

## Data fixes

### Five hours of the blackout on 20 January 2019 are set to missing

- **Reason:** The source has a straight line between the loads at 11:00 and 17:00. The original has the
  measured load, which was very low during a national blackout.
- **Affected values:** 5, from 12:00 to 16:00. All other values are equal to the original.
- **Example:** The load at 12:00 is 764.24 MWh in the source and 85.19 MWh in the original.
- **Original content:** The column `nat_demand` in `continuous dataset.csv` of the original data has the
  measured loads. The interpolated values are in the `elf` folder of GIFT-Eval Pretrain.
