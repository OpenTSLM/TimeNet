"""Reuse M4's pinned observations and split groups with calculated numeric targets."""

from collections.abc import Sequence
from dataclasses import dataclass
import hashlib

import numpy as np

from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Split
from timenet_connectors.alignment.references import AlignmentFamily, AlignmentReference, ReferencedValue, SourcePosition
from timenet_connectors.datasets.opentslm.m4_caption.connector import (
    M4_SERIES,
    M4CaptionConnector,
    M4CaptionReader,
    M4CaptionSeries,
)


@dataclass(frozen=True)
class M4Description:
    """A distinct description view; its input remains the complete source history."""

    series: M4CaptionSeries
    view: int = 0

    def reference(self) -> AlignmentReference:
        """Select positions using a stable series-specific permutation.

        Returns:
            Exact float32 round-trip targets and their original source indices.
        """
        seed = int.from_bytes(hashlib.sha256(self.series.m4_id.encode()).digest()[:8], "little")
        rng = np.random.default_rng(seed)
        indices = rng.permutation(len(self.series.values))
        # Rotating the same permutation guarantees a distinct ordered description.
        indices = np.roll(indices, self.view)[:8]
        answers = []
        for index in indices:
            position = SourcePosition(channel="value", index=int(index))
            answers.append(
                ReferencedValue(
                    label=position.label(),
                    value=str(self.series.values[index]),
                    sources=(position,),
                    dtype="float32",
                )
            )
        return AlignmentReference(family=AlignmentFamily.M4, group_id=self.series.m4_id, answers=tuple(answers))

    def create_record(self) -> Record:
        """Retain the exact source dtype and every observation in its original order."""
        signal = Signal.from_values(self.series.values, spec=M4_SERIES, name="value", time_axis=OrdinalAxis())
        return Record(
            sources=[Source("M4", signals=[signal])],
            metadata={"m4_id": self.series.m4_id, "frequency": self.series.frequency.value},
        )


class DirectAlignmentM4Connector(M4CaptionConnector):
    """Use the existing download, source checksum, reader and precomputed split contract."""

    def convert(self, releases: list[M4CaptionReader]) -> TimeFDataset:
        """Build calculated descriptions while keeping all held-out source groups held out.

        Returns:
            The new alignment dataset, independent of the original caption tasks.

        Raises:
            TimeNetConnectorError: If the pinned release's training population changed.
        """
        (reader,) = releases
        splits = reader.split_series(reader.read_series())
        dataset = TimeFDataset(metadata=self.metadata())
        expected_training_series = 79436
        for split, series in splits.items():
            if split is Split.TRAIN:
                if len(series) != expected_training_series:
                    raise TimeNetConnectorError(
                        f"Expected {expected_training_series} M4 training series, got {len(series)}"
                    )
                selected = series
            else:
                count = 2000 if split is Split.VALIDATION else 4000
                selected = self.select_evaluation_series(series, count)
            for ordinal, item in enumerate(selected):
                description = M4Description(item)
                record = dataset.add_record(description.create_record())
                dataset.add_task(description.reference().create_task(record, split=split))
                if split is Split.TRAIN and ordinal < 80000 - expected_training_series:
                    additional = M4Description(item, view=1)
                    dataset.add_task(additional.reference().create_task(record, split=split))
        return dataset

    @staticmethod
    def select_evaluation_series(series: Sequence[M4CaptionSeries], count: int) -> list[M4CaptionSeries]:
        """Select a reproducible proportional sample from one already held-out split.

        Returns:
            Selected source series without changing their split assignments.

        Raises:
            TimeNetConnectorError: If the requested held-out population is unavailable.
        """
        if len(series) < count:
            raise TimeNetConnectorError(f"Need {count} held-out M4 series, received {len(series)}")
        rng = np.random.default_rng(20261129)
        indices = rng.choice(len(series), count, replace=False)
        return [series[int(index)] for index in indices]


CONNECTOR = DirectAlignmentM4Connector
