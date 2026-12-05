# Task 186001

`tsaqa/tsaqa-benchmark@1.1.0` · `BasicPromptRenderer()`

## Input

<!-- signal: record 1 / raw_ts_0 / raw_ts, 9 steps, 9 values -->
![raw_ts](signal-1-raw_ts.png)

```text
meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
series_label: Given series
```

<!-- signal: record 1 / raw_ts_1 / raw_ts, 9 steps, 9 values -->
![raw_ts](signal-2-raw_ts.png)

```text
meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
series_label: Time series A
```

<!-- signal: record 1 / raw_ts_2 / raw_ts, 9 steps, 9 values -->
![raw_ts](signal-3-raw_ts.png)

```text
meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
series_label: Time series B
```

<!-- signal: record 1 / raw_ts_3 / raw_ts, 9 steps, 9 values -->
![raw_ts](signal-4-raw_ts.png)

```text
meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
series_label: Time series C
```

<!-- signal: record 1 / raw_ts_4 / raw_ts, 9 steps, 9 values -->
![raw_ts](signal-5-raw_ts.png)

```text
meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
series_label: Time series D
```

```text
The given time series is the first patch of the sequence.
Below are the remaining patches, labeled as A, B, C, and D.
Arrange A, B, C, D in the correct order to reconstruct the original sequence.

Patches:
A: Time series A
B: Time series B
C: Time series C
D: Time series D

```

## Target

```text
C,A,B,D
```
