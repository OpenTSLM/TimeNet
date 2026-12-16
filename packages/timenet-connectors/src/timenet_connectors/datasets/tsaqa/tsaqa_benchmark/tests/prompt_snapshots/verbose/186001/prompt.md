# Task 186001

Temporal relationship, test row 18000: four patches of daily Walmart sales, 9 values each. Two patches are all 0, so the order of those two is ambiguous in the source.

`tsaqa/tsaqa-benchmark@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: raw_ts_0
```

<!-- signal: raw_ts, 9 steps, 9 values -->
![raw_ts](signal-1-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
      series_label: Given series
```

```text
  Source: raw_ts_1
```

<!-- signal: raw_ts, 9 steps, 9 values -->
![raw_ts](signal-2-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
      series_label: Time series A
```

```text
  Source: raw_ts_2
```

<!-- signal: raw_ts, 9 steps, 9 values -->
![raw_ts](signal-3-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
      series_label: Time series B
```

```text
  Source: raw_ts_3
```

<!-- signal: raw_ts, 9 steps, 9 values -->
![raw_ts](signal-4-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
      meta_info: A time series of daily unit sales counts for a single product (SKU) at one Walmart store.
      series_label: Time series C
```

```text
  Source: raw_ts_4
```

<!-- signal: raw_ts, 9 steps, 9 values -->
![raw_ts](signal-5-raw_ts.svg)

```text
    Channel raw_ts: TSAQA raw series.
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
