# Fixture

`rows.jsonl.gz` holds the 12 rows of three windows of `task_merged_dev_with_labels_tiers.jsonl` at source
revision `933abb30da02117480c78bf70e9a30d6c05ab93e`, unchanged and in source order. Each window is the smallest of
its source:

- `tsb_000050` (PSML). Every channel but `time_position_in_day` is NaN from 2018-12-31 01:00 to 23:00.
- `tsb_000098` (Causal Chambers).
- `tsb_000190` (FreshRetailNet), with stock-outs in `sales_censored`.

The file is compressed because the rows serialize each series up to five times. To rebuild it byte for byte from the
downloaded file, run this from the `fixtures` folder:

```python
import gzip
import json

keep = {"tsb_000050", "tsb_000098", "tsb_000190"}
with (
    open("task_merged_dev_with_labels_tiers.jsonl", encoding="utf-8") as source,
    gzip.GzipFile("rows.jsonl.gz", "wb", mtime=0) as fixture,
):
    for line in source:
        if json.loads(line)["sample_id"] in keep:
            fixture.write(line.encode())
```
