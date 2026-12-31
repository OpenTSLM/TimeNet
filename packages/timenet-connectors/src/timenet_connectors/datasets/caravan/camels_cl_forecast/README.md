# CAMELS-CL daily river discharge forecasting

## Data fixes

- **One gauge is left out.** Caravan rounds discharge to 0.01 mm/day. The gauge `camelscl_3041004` then has the value 0
  on each of its 6,467 observed days. In CAMELS-CL its discharge is never zero: the median is 0.0002 mm/day. The
  original values are in `q_mm_day.csv` of the January 2022 version, at <https://www.cr2.cl/camels-cl/>.
