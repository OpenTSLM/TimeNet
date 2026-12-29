# GIFT-Eval Oikolab weather forecasting

Forecasting tasks from eight hourly weather variables near Monash University in Clayton, Australia.
See `dataset.yaml` for the description.

## Data fixes

### Overflowed pressures become missing values

- **Reason:** The source once stored the mean sea level pressure as 16-bit integers in steps of 0.1 Pa.
  Pressures above about 103,280 Pa wrapped around, so most of them are 65,536 × 0.1 = 6,553.6 Pa too
  low. At the edges of these periods, some hours are shifted by only a part of that amount.
  A comparison with the ERA5 reanalysis from [Open-Meteo](https://open-meteo.com/) confirms this: the
  affected hours are 1,100 to 6,573 Pa below ERA5, and every other hour is within about 100 Pa of it.
- **Affected values:** 1,603 of the 100,057 hours of item `T4`. 1,457 are shifted by the full amount and
  146 by a part of it. The other seven items are unchanged.
- **Example:** At 2010-03-11 05:00 UTC the source has 97,978.53 Pa. ERA5 has 103,290 Pa.
- **Rule:** A period begins with a drop of more than 800 Pa within one hour and ends when sudden rises
  have made up for it. The largest hourly change outside these periods is 514 Pa. All values in a
  period become missing, because the partly shifted ones cannot be restored from the source.
- **Original content:** Item `T4` in the folder `oikolab_weather` of
  [GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain), and series `T4` in
  the [Monash archive](https://zenodo.org/records/5184708).
