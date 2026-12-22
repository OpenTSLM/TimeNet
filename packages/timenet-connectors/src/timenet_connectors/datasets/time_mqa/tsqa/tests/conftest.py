from collections.abc import Callable
import csv
from pathlib import Path

import pytest

from timenet_connectors.datasets.time_mqa.tsqa.release import ReleaseFileSpec


@pytest.fixture
def write_part(tmp_path: Path) -> Callable[[ReleaseFileSpec, list[dict[str, str]]], dict[str, Path]]:
    """Test rows are written using the header of the selected release CSV."""

    def write(part: ReleaseFileSpec, rows: list[dict[str, str]]) -> dict[str, Path]:
        path = tmp_path / Path(part.filename).name
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=part.columns)
            writer.writeheader()
            writer.writerows(rows)
        return {part.key: path}

    return write
