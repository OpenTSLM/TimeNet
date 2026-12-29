# Building Data Genome 2 (Bear site) electricity forecasting

Hourly electricity use of 91 campus buildings, from the `bdg-2_bear` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The original data is in
the [repository of the Building Data Genome Project 2](https://github.com/buds-lab/building-data-genome-project-2).

## Data fixes

### Invented values are set to missing

- **Reason:** The [cleaned meter file](https://github.com/buds-lab/building-data-genome-project-2/blob/master/data/meters/cleaned/electricity_cleaned.csv)
  of the authors has gaps. The [BuildingsBench script](https://github.com/NatLabRockies/BuildingsBench/blob/main/scripts/data_generation/download_and_process_buildingsbench.py)
  fills them: up to 168 hours from each side of a gap are interpolated linearly, and the hours that
  remain become 0. GIFT-Eval Pretrain has the same values.
- **Affected values:** 7,598 of 1,482,312 values, in 2,013 gaps over all 91 buildings. 7,406 of them are
  interpolated and 192 are zeros. In 7,536 of these hours the raw meter file has no reading either. In the
  other 62 it has a reading of exactly zero, which the authors removed as wrong.
- **Example:** `Bear_assembly_Jose` has no readings from 20:00 on 2017-10-24 to 08:00 on 2017-10-26. The
  source holds a straight line from 378.75 to 398.0 kWh there. 55 buildings have a gap at this time. All
  192 zeros are in `Bear_education_Deena`, in the middle of a gap of 528 hours in January 2017.
- **Method:** `missing_hours.csv` lists each gap with its first step, counted from the start of the
  series, and its number of steps. It is derived from the cleaned meter file of the authors.
- **Original content:** The filled values are in the `bdg-2_bear` folder of GIFT-Eval Pretrain.

All other values equal those in the cleaned meter file and in the raw one.
