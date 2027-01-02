"""How the task folders of one original dataset are converted."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import TypeAlias

from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.reader import TimeFReader
from timenet.types import Annotation, LabelSet, Task
from timenet.types.reference_keys import ParentAlias
from timenet.types.references import DatasetRef
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case


@dataclass(frozen=True)
class OriginalDataset:
    """The release of an original dataset that the benchmark took its recordings from."""

    release: DatasetRef
    """The release, such as ``physionet/cgmacros@1.0.0``."""
    records: Mapping[str, JsonMapping]
    """The metadata of the original records, keyed by their source IDs."""

    @classmethod
    def read(cls, release: DatasetRef, reader: TimeFReader) -> "OriginalDataset":
        """Reads the metadata of all records of a release.

        Returns:
            The original dataset.
        """
        records = {
            str(record.metadata["source_record_id"]): record.metadata
            for record in reader.iter_records(with_annotations=False)
        }
        return cls(release, records)

    def metadata_of(self, source_id: str) -> JsonMapping:
        """Looks up the metadata of an original record.

        Returns:
            The metadata.

        Raises:
            TimeNetConnectorError: If the release has no record with this source ID.
        """
        if source_id not in self.records:
            raise TimeNetConnectorError(f"{self.release} has no record {source_id!r}")
        return self.records[source_id]

    def lineage(self, source_id: str) -> dict[str, str]:
        """Names an original record in the metadata of a record that was made from it.

        Returns:
            The metadata entries.
        """
        self.metadata_of(source_id)
        return {"parent_dataset": str(self.release), "parent_record": source_id}


CaseConverter: TypeAlias = Callable[[Case, OriginalDataset], Task]
"""Converts one case to a task. The task refers to the new records that belong to the case."""


@dataclass(frozen=True)
class HeartsCorpus:
    """The task folders that the benchmark made from one original dataset."""

    parent_alias: ParentAlias
    """The alias of the original dataset on the dataset card."""
    converters: Mapping[str, CaseConverter]
    """The converter of each task folder, in the order of the tasks in the dataset."""


def named_label_set(name: str, *labels: str) -> LabelSet:
    """Builds the ordered answer options of a classification task.

    Returns:
        The label set. Its name says what the label describes.
    """
    return LabelSet(labels, ordered=True, annotations=(Annotation(key="name", value=name),))
