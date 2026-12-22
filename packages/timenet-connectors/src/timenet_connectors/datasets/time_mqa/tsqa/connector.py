"""Records and tasks built from the TSQA release files."""

from collections.abc import Callable, Mapping
from pathlib import Path

from timenet.dataset import TimeFDataset
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.time_mqa.tsqa.anomaly_detection import AnomalyDetectionRow
from timenet_connectors.datasets.time_mqa.tsqa.release import (
    SOURCE_FILES,
    ReleaseFile,
    ReleasePart,
    ReleaseRow,
    TaskFamily,
    TaskRow,
)


_PARSERS: Mapping[TaskFamily, Callable[[ReleaseRow], TaskRow]] = {
    TaskFamily.ANOMALY_DETECTION: AnomalyDetectionRow.from_release_row,
}
"""Row parsers keyed by the task family they support."""


class TimeMqaConnector(
    BaseHuggingFaceConnector,
    hf_repo="Time-MQA/TSQA",
    source_revision="a7f9e95667b695d2647b9eff92bb6a38b5183a34",
    source_files=SOURCE_FILES,
):
    """Connector for the ``Time-MQA/TSQA`` release on Hugging Face."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Source rows are sent to the parser for their task family.

        Args:
            files: Local paths of the downloaded CSV files.

        Returns:
            The dataset populated with records and tasks.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for part, path in files.items():
            for row in ReleaseFile(part=ReleasePart(part), path=path).read_rows():
                _PARSERS[row.family](row).add_records_and_task_to(dataset)
        return dataset


CONNECTOR = TimeMqaConnector
