"""Read the three HiTSR levels from the authors' numerical JSON release.

The difficulty levels describe questions. Each row supplies its own complete signals,
including unequal-length series in comparisons. No external signal lookup is needed.
"""

from collections.abc import Iterator, Mapping
import json
from pathlib import Path

from timenet.dataset import TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Split, Task
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.november_rain.hitsr.source import ROW_TYPES_BY_LEVEL, SOURCE_FILES
from timenet_connectors.sources.readers import JsonArrayDataReader


class HiTSRConnector(
    BaseHuggingFaceConnector,
    hf_repo="November-Rain/HiTSR",
    source_revision="566be99bf403051df326eeb883d4e3888cbe508b",
    source_files=SOURCE_FILES,
):
    """Build numerical-input tasks from the pinned HiTSR release."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Read the released train and test files in order.

        Returns:
            The dataset with original sample values, question variants and split membership.

        Raises:
            TimeNetConnectorError: If the supplied file set differs from the pinned release.
        """
        if files.keys() != self.SOURCE_FILES.keys():
            raise TimeNetConnectorError(
                f"HiTSR source file mismatch: {sorted(files.keys() ^ self.SOURCE_FILES.keys())}"
            )
        excluded_samples = json.loads(Path(__file__).with_name("excluded_samples.json").read_text(encoding="utf-8"))
        excluded = {(filename, entry["id"]) for filename, entries in excluded_samples.items() for entry in entries}
        dataset = TimeFDataset(metadata=self.metadata())

        def tasks() -> Iterator[Task]:
            for filename in self.SOURCE_FILES:
                partition, name = filename.split("/")
                row_type = ROW_TYPES_BY_LEVEL[name.split("_")[0]]
                split = Split.from_name(partition.lower())
                for row in JsonArrayDataReader(files[filename], row_type).iter_rows():
                    if (filename, row.id) not in excluded:
                        yield row.task(dataset, filename, split)

        dataset.add_tasks(tasks())
        return dataset


CONNECTOR = HiTSRConnector
