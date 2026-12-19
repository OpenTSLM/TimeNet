"""The five HEARTS task releases are combined into one benchmark."""

from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import TimeFDataset
from timenet.errors import TimeNetConnectorError


class HeartsConnector(BaseConnector[None]):
    """Every published case is imported from its corpus with the original task and signal references."""

    def download(self, cache_dir: Path) -> None:
        """All inputs are supplied by the pinned parent releases."""

    def compose(self, _raw_refs: None, context: BuildContext) -> TimeFDataset:
        """Combine the tasks in the order used by the original benchmark.

        Returns:
            The benchmark with a reference to each source payload.

        Raises:
            TimeNetConnectorError: If a corpus has no test cases.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        # Corpus and case order determine the task IDs used by existing consumers.
        for alias in sorted(dataset.metadata.parents):
            parent = context.parents[alias]
            task_ids = sorted(parent.read_task_table()["task_id"].to_pylist())
            if not task_ids:
                raise TimeNetConnectorError(f"HEARTS parent {alias} has no tasks")
            dataset.import_from(parent, alias=alias, tasks=task_ids)
        return dataset


CONNECTOR = HeartsConnector
