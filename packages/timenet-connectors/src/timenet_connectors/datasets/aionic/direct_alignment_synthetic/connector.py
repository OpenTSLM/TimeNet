"""Register the complete deterministic alignment corpus with native TimeNet tasks."""

from collections.abc import Iterable, Iterator
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.dataset import TimeFDataset
from timenet.types import Split
from timenet_connectors.alignment.synthetic import SYNTHETIC_FAMILIES, SyntheticRecording


class DirectAlignmentSyntheticConnector(BaseConnector[Iterable[SyntheticRecording]]):
    """Build descriptions for training and retrieval questions for held-out evaluation."""

    # Synthetic sources require no I/O; the public connector contract still takes a cache path.
    def download(self, cache_dir: Path) -> Iterator[SyntheticRecording]:  # ruff: ignore[no-self-use, unused-method-argument]
        """Yield fixed recording recipes without retaining decoded observations.

        Returns:
            The versioned recording plan.
        """
        return DirectAlignmentSyntheticConnector.recordings()

    @staticmethod
    def recordings() -> Iterator[SyntheticRecording]:
        """Enumerate every source family with deterministic split counts.

        Yields:
            One recipe for each published task.
        """
        totals = ((Split.TRAIN, 480000), (Split.VALIDATION, 4000), (Split.TEST, 8000))
        for split, total in totals:
            per_family, remainder = divmod(total, len(SYNTHETIC_FAMILIES))
            for ordinal, family in enumerate(SYNTHETIC_FAMILIES):
                count = per_family + int(ordinal < remainder)
                for index in range(count):
                    yield SyntheticRecording(family, split, index)

    def convert(self, recordings: Iterable[SyntheticRecording], /) -> TimeFDataset:
        """Create lazy records and references, using the normal TimeNet writer downstream.

        Returns:
            The complete native dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for recording in recordings:
            record = dataset.add_record(recording.create_record())
            dataset.add_task(recording.reference().create_task(record, split=recording.split))
        return dataset


CONNECTOR = DirectAlignmentSyntheticConnector
