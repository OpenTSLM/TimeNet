"""The HEARTS benchmark, converted from its pinned release."""

from collections.abc import Mapping
from pathlib import Path

from timenet.connectors.context import BuildContext
from timenet.dataset import TimeFDataset
from timenet.values_backends import ValuesBackend
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import REPO, REVISION, Case
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros import CGMACROS
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import OriginalDataset
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara import COSWARA
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid import COUGHVID
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod import HARESPOD
from timenet_connectors.datasets.yang_ai_lab.hearts.vctk import VCTK


CORPORA = (CGMACROS, COSWARA, COUGHVID, HARESPOD, VCTK)
"""The parts of the benchmark. Their order, the order of their task folders and the case numbers set the task IDs."""


class HeartsConnector(
    BaseHuggingFaceConnector,
    hf_repo=REPO,
    source_revision=REVISION,
    source_files={folder: f"{folder}/*.pkl" for corpus in CORPORA for folder in corpus.converters},
):
    """Converts the case files of the benchmark. Each new record names the original record that it was made from."""

    # The meal photographs are tensors, which the Parquet backend does not store.
    values_backend = ValuesBackend.ZARR

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """Converts the cases of all task folders.

        Args:
            files: The local directory of each task folder.
            context: The original datasets that the card declares as parents.

        Returns:
            The benchmark.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for corpus in CORPORA:
            alias = corpus.parent_alias
            original = OriginalDataset.read(context.references[alias], context.parents[alias])
            for folder, convert_case in corpus.converters.items():
                for case in Case.read_folder(folder, files[folder]):
                    task = convert_case(case, original)
                    for record in task.named_records():
                        dataset.add_record(record)
                    dataset.add_task(task)
        return dataset


CONNECTOR = HeartsConnector
