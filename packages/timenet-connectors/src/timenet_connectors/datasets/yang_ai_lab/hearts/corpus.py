"""The contract between the HEARTS connector and the corpus folders of the release."""

from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import ClassVar, Generic

from timenet.dataset import TimeFDataset
from timenet.reader import TimeFReader
from timenet.types.reference_keys import ParentAlias
from timenet.types.references import DatasetRef
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, TaskDefT, iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import ParentRecords


class HeartsCorpus(ABC, Generic[TaskDefT]):
    """One corpus folder of the HEARTS release, with the original dataset that its cases were selected from."""

    parent_alias: ClassVar[ParentAlias]
    """The alias of the original dataset on the dataset card."""
    tasks: Mapping[str, TaskDefT]
    """Task definitions keyed by directory, in benchmark order."""

    def __init__(self, tasks: Mapping[str, TaskDefT]) -> None:
        self.tasks = tasks

    @abstractmethod
    def parent_record_ids_of_case(self, case: Case[TaskDefT]) -> Iterable[str]:
        """The source IDs of the original records that a case was selected from are returned."""

    @abstractmethod
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[TaskDefT], parent: ParentRecords) -> None:
        """The records and the task of one case are added to the dataset."""

    def add_cases_to_dataset(
        self, dataset: TimeFDataset, release_root: Path, parent: TimeFReader, parent_release: DatasetRef
    ) -> None:
        """All cases of the corpus are added in benchmark order.

        The cases are read twice. The first pass collects the original records that the cases
        need, so that only these records are kept from the original release.

        Args:
            dataset: The dataset that receives the records and tasks.
            release_root: The directory of the HEARTS release.
            parent: A reader of the original release.
            parent_release: The original release that ``parent`` reads.
        """
        requested = {
            source_id
            for case in iter_cases(release_root, self.tasks)
            for source_id in self.parent_record_ids_of_case(case)
        }
        records = ParentRecords.read_requested_from_release(parent, parent_release, requested)
        for case in iter_cases(release_root, self.tasks):
            self.add_case_to_dataset(dataset, case, records)
