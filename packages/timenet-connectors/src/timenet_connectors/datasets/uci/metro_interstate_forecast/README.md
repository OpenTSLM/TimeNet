# Interstate 94 traffic volume

This connector converts the hourly traffic volume of the UCI dataset
[Metro Interstate Traffic Volume](https://archive.ics.uci.edu/dataset/492/metro+interstate+traffic+volume)
into forecasting tasks.

## Data fixes

**The repeated hour in autumn is missing.** The source gives local time. When summer time ends, the
hour from 01:00 to 02:00 occurs twice, but the source has one traffic volume for it. It does not say
which of the two hours it counted. The connector marks both hours as missing. This removes four values:

| Local time | Traffic volume in the source |
| --- | ---: |
| 2012-11-04 01:00 | 730 |
| 2015-11-01 01:00 | 779 |
| 2016-11-06 01:00 | 539 |
| 2017-11-05 01:00 | 629 |

The original values are in `Metro_Interstate_Traffic_Volume.csv.gz`, in the archive of the UCI dataset.

## Known problems

Some hours of 2016 have exactly the traffic volume of the same hour on the day before. The longest
blocks are on Sunday 31 July from 13:00 to 23:00, and on Sunday 23 October from 16:00 to 23:00. Real
counts do not repeat like this, so the values are probably estimates. The source does not mark them,
and the connector leaves them as they are.
