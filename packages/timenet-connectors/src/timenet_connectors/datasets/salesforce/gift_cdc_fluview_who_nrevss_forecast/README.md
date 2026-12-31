# CDC FluView influenza laboratory tests

Weekly counts of influenza tests from [CDC FluView](https://gis.cdc.gov/grasp/fluview/fluportaldashboard.html),
converted from the `cdc_fluview_who_nrevss` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain).

The release has no channel names. The
[script that built it](https://github.com/SalesforceAIResearch/uni2ts/blob/main/src/uni2ts/data/builder/lotsa_v1/others.py)
and a comparison with CDC's files give the four channels: specimens tested, influenza A, influenza B and
H3N2v. Influenza A is the sum of CDC's columns for its subtypes, without H3N2v. Until week 39 of 2015, all
rows except the ones below equal CDC's files. After that, CDC has revised some weeks.

## Data fixes

The original content is in the pinned release of GIFT-Eval Pretrain, under the same item identifiers.

### Season totals in the state series

CDC publishes public health laboratories by state only as totals of a season. The script reads
"Season 2015-16" as week 16 of 2015, and then adds weekly counts of clinical laboratories from unrelated
rows. This puts 9 wrong rows in each of the 54 state series: row 238, and the last 8 rows. For example,
the Alabama row for "2020-21" has 15,402 specimens: 15,011 of the season, and 391 of one week in Colorado.
The connector drops these rows. The 261 rows that remain equal CDC's weekly file.

### Census divisions in the HHS regions

Until week 39 of 2008, CDC's file for the HHS regions holds the counts of the nine census divisions, in
their order, with small differences in 4 weeks. Region 3, for example, equals the East North Central division (Illinois to Wisconsin) in all
574 weeks, although region 3 is Pennsylvania and its neighbours. Region 10 has 0 specimens in all but two
of these weeks. From week 40 of 2008, the regions are right. The connector drops the first 574 weeks of
regions 2 to 10. Region 1 consists of the same states as New England, so it keeps them.

### Weeks without reports

- States: CDC writes "X" if a state has no data. The release has 0 in all four channels. The connector
  sets these 2,370 weeks to null, for example the first 13 weeks of Idaho.
- Country, census divisions and HHS region 1: from 1998 to 2001, CDC's files have 0 specimens in many weeks
  between 21 and 39, for the whole country in up to 19 weeks in a row. CDC
  [reports](https://www.cdc.gov/mmwr/preview/mmwrhtml/ss5107a1.htm) that the WHO laboratories did not
  report weekly in summer. The connector sets these 623 weeks to null.

### Areas without reports

Florida, New Jersey, Rhode Island and New York City have "X" in every week, and the Virgin Islands have 0
specimens in every week. The connector leaves these 5 items out.

### Start dates

The script counts weeks from the first Monday of a year and uses the last day of a week. CDC weeks start on
Sunday and are numbered differently. The release therefore starts on 1997-10-12 and 2010-10-10, but week 40
starts on 1997-09-28 and 2010-10-03. The `start` in the metadata has the correct dates.
