# Test fixtures

`fixtures/<split>.json` contains a JSON array of real rows from release
`883dcb0f96e0d1c8fd3806f35548ff1f2058a9cd`, copied with every column as published.
All cell values remain strings, including the JSON inside `raw_ts`, `input_ts`, and `meta_info`.
Tests write these rows to temporary Parquet files using the explicit published column types in
`source_fixtures.py`, so conversion still exercises the production Parquet reader. Each row is the smallest one of its kind,
plus the copies that make a source issue.

| File | Release rows, in fixture order |
| --- | --- |
| `train.json` | 31492, 344, 58715, 55206, 97985, 88586, 105647, 124117, 108026, 111614, 68522, 64476, 126163, 126422, 70268, 4591, 135829, 120546 |
| `val.json` | 2950 |
| `test.json` | 39798 |

- train holds one row of each task, published question type and format, and one data transformation
  question per transform.
- Rows 126163 and 126422 are `ordering` rows that ask a true-or-false and a multiple-choice question.
- Row 4591 asks the classification question of val row 2950, under another UCR dataset's name.
- Row 135829 asks the puzzle of test row 39798, with another answer.
- Row 120546 is a true-or-false first-order difference question about zeros, answered `F`.

To regenerate a fixture, download the pinned release's `<split>.parquet` and export the rows
above in the listed order. Serialize the list of rows only; do not parse or rewrite JSON inside cells.
The tests need the published column names and Arrow types, but not pandas index metadata.

```python
import json
from pathlib import Path

import pyarrow.parquet as pq

table = pq.read_table("train.parquet")
rows = [31492, 344, ...]  # the train row list above
text = json.dumps(table.take(rows).to_pylist(), ensure_ascii=False, indent=2) + "\n"
Path("fixtures/train.json").write_text(text)
```
