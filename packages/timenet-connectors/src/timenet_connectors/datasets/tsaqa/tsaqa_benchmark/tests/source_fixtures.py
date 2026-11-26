import json
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from timenet.types import Split


FIXTURES = Path(__file__).parent / "fixtures"
SPLITS = {"train": Split.TRAIN, "val": Split.VALIDATION, "test": Split.TEST}
# These are the published column types, including the JSON arrays stored as strings.
SOURCE_SCHEMA = pa.schema(
    [
        ("task", pa.string()),
        ("question_type", pa.string()),
        ("input_ts", pa.string()),
        ("meta_info", pa.string()),
        ("question", pa.string()),
        ("answer", pa.string()),
        ("domain", pa.string()),
        ("dataset", pa.string()),
        ("raw_ts", pa.string()),
    ]
)


def published() -> dict[tuple[str, int], dict[str, str]]:
    return {
        (f"{name}.parquet", index): row
        for name in SPLITS
        for index, row in enumerate(json.loads((FIXTURES / f"{name}.json").read_text()))
    }


def write_source_files(directory: Path) -> dict[str, Path]:
    source_files = {}
    for name, split in SPLITS.items():
        rows = json.loads((FIXTURES / f"{name}.json").read_text())
        path = directory / f"{name}.parquet"
        pq.write_table(pa.Table.from_pylist(rows, schema=SOURCE_SCHEMA), path)
        source_files[split.value] = path
    return source_files
