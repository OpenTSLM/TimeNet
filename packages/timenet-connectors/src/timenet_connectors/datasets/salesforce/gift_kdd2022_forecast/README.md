# KDD Cup 2022 wind power forecasting

This connector converts the source `kdd2022` of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain) into forecasting
tasks. The original is `sdwpf_245days_v1.csv` in the
[SDWPF release](https://doi.org/10.6084/m9.figshare.24798654). All ten channels of all 134 turbines
equal this file, up to 32-bit rounding, with the same missing readings. The item ID is the `TurbID`.
The connector leaves out the last 3,024 steps, which contain the test periods of `kdd_cup_2022_10T` and
`kdd_cup_2022_30T` in the
[FEV benchmark](https://github.com/autogluon/fev/blob/main/benchmarks/fev_bench/tasks.yaml).

## Data fixes

The fix changes only the `start` in the metadata of the records. All values equal the source.

- **Placeholder start (134 records).** The competition file numbers the days from 1 to 245 and has no
  dates. GIFT-Eval Pretrain gives day 1 the date 2020-01-01. The connector sets it to 2020-05-01. For
  example, turbine 1 starts at 2020-05-01 00:10 in place of 2020-01-01 00:10.

The authors later published two years of the same data with dates, in `sdwpf_2001_2112_full.parquet`.
With day 1 at 2020-04-30 16:00 on the clock of that file, the power is equal at all 1,558,910 steps
that both files have. In 2020 that clock is UTC: the outside temperature is highest at about 09:00, but
at about 17:00 in 2021 and in the competition file. Day 1 is therefore 1 May 2020 in China Standard
Time (UTC+08:00).

The original dates are in the `start` column of `kdd2022` in GIFT-Eval Pretrain.
