# Smart* home electricity forecasting

This connector converts the `smart` source of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The data comes from the
Home dataset in the 2017 release of [UMass Smart*](https://traces.cs.umass.edu/docs/traces/smartstar/).
[BuildingsBench](https://github.com/NatLabRockies/BuildingsBench) averaged it to hours.

`item_id` is the name of the home in the original. The values are the column `use [kW]` (`Usage [kW]` in HomeF)
of `meter1`, or of `meter2` in HomeF.

## Data fixes

The connector replaces 22 of the 95,709 values with missing values. The original content is in the source
folder of GIFT-Eval Pretrain, and the readings are in the `Home*-electrical.tar.gz` files of UMass Smart*.

**Interpolated hours (11 values).** The clocks skip one hour when daylight saving time starts, so the
original has no readings from 02:00 to 03:00 on 9 March 2014, 8 March 2015 and 13 March 2016. BuildingsBench
filled the hour with linear interpolation. HomeB, HomeC and HomeF have three of these values, HomeD and HomeG
have one. For example, HomeB has 0.4057 kW at 2014-03-09 03:00.

**False zeros of HomeF (11 values).** At times in 2015 the total use in the original is exactly 0, while the
circuits of the same meter still draw power. The connector removes the hours in which at least half of the
readings are such zeros:

- 28 October, the hours that end at 07:00 and 08:00.
- 2 November, the hours that end at 14:00 to 20:00.
- 23 November, the hours that end at 13:00 and 14:00.

Nine of these hours are 0 in the source. The hours that end at 07:00 on 28 October and at 13:00 on
23 November are averages of real readings and zeros, and therefore too low. For example, the source has 0 kW
for 2 November 20:00, while the circuits used 0.5 kW on average.
