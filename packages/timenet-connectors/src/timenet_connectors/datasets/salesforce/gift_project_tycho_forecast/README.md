# Project Tycho weekly disease report forecasting

Weekly case and death counts of 32 diseases in US states and cities, from the `project_tycho` folder of
[GIFT-Eval Pretrain](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain). The original data is
[Project Tycho Level 2, version 1.1.0](https://doi.org/10.5281/zenodo.12608994). All 1,182,557 counts in
the source occur in the original for the same place, disease and week.

## Data fixes

The connector sets 498 values to missing. They are also in the original data, which Project Tycho
transcribed from printed tables. The original values are in the `project_tycho` folder of GIFT-Eval
Pretrain and in the Project Tycho file.

### Populations in place of chickenpox cases

- **Reason:** The value is the population of the city, which the printed tables list next to the
  cases. *Public Health Reports* prints 73,129 as the population of Portland in
  [April 1925](https://stacks.cdc.gov/view/cdc/68232), and 36,771 as that of Waterloo in
  [July 1927](https://stacks.cdc.gov/view/cdc/68361).
- **Affected values:** 2, for Portland (Maine) in the week of 1925-04-05 and Waterloo (Iowa) in the week
  of 1927-10-09.
- **Example:** Portland has 9, 73,129 and 8 cases in three successive weeks.

### Chlamydia cases in place of giardiasis cases

- **Reason:** The giardiasis counts of the week of 2006-08-27 equal the chlamydia counts in
  [MMWR 55(35)](https://www.cdc.gov/mmwr/PDF/wk/mm5535.pdf), Table II.
- **Affected values:** 11, one for each state with a count in that week.
- **Example:** California has 1,320 giardiasis cases in the source. The printed table has 43 giardiasis
  cases and 1,320 chlamydia cases.

### Smallpox cases in September 1948

- **Reason:** The source has 287 cases in 15 states in the week of 1948-09-05. In every other week of
  1948, all states of the source together have at most 5. The counts probably belong to another
  column of the printed table, which was not available for a check.
- **Affected values:** 15, one for each state with a count in that week.
- **Example:** Texas has 70 cases.

### Estimated deaths from pneumonia and influenza

- **Reason:** CDC printed the same numbers week after week for cities that sent no reports, with the
  footnote "Data not available. Figures are estimates based on average of past 4 weeks." See for example
  [MMWR 37(9)](https://cdr.creighton.edu/server/api/core/bitstreams/1535ae78-8afd-432d-a2a7-bfe33231f7d4/content),
  Table IV. The footnote was checked in issues up to December 1988. After that, the source repeats the
  same estimates until the end of the periods below.
- **Affected values:** 470: Chicago from 1984-11-18 to 1990-12-23 (300), Houston from 1987-03-01 to
  1990-11-11 (149), and Wichita from 1988-07-03 to 1988-11-20 (21).
- **Example:** Chicago has 16 deaths in every week from 1986-05-11 to 1990-12-23.
