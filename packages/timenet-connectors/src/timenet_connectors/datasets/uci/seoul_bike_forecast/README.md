# Seoul bike sharing demand

This connector converts the hourly bike rentals of the UCI dataset
[Seoul Bike Sharing Demand](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand) into
forecasting tasks.

## Data fixes

**Hours without service are missing values.** The source has 295 hours with `Functioning Day` = `No`,
and all of them have a count of 0. No other hour has a count of 0. They cover 12 full days and the
hours 00:00 to 06:00 of 6 October 2018. The connector marks them as missing.

The zeros are not real counts. The city publishes the
[daily number of rentals](https://data.seoul.go.kr/dataList/OA-14994/F/1/datasetView.do), and it has
rentals on each of these days:

| Day | Sum in the source | Rentals reported by the city |
| --- | ---: | ---: |
| 2018-04-11 | 0 | 25,557 |
| 2018-09-18 | 0 | 57,691 |
| 2018-10-09 | 0 | 61,525 |

The original counts are in the columns `Rented Bike Count` and `Functioning Day` of
`SeoulBikeData.csv`, in the archive of the UCI dataset.

## Known problems

The daily sums of the source are lower than the numbers of the city on every day that both cover. The
source has about 90 percent of the rentals in January 2018 and about 57 percent at the end of November
2018. The authors do not explain the difference, so the connector leaves the counts as they are.
