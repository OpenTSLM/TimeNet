"""The HEARTS benchmark, built from the pinned release and the original datasets of its corpora."""

from collections.abc import Mapping
from pathlib import Path
from typing import Any

from timenet.connectors.context import BuildContext
from timenet.dataset import TimeFDataset
from timenet.values_backends import ValuesBackend
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.corpus import CgmacrosCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.corpus import CoswaraCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.corpus import CoughvidCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.corpus import HarespodCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.release import REPO, REVISION
from timenet_connectors.datasets.yang_ai_lab.hearts.vctk.corpus import VctkCorpus


CASES = "cases"
"""The part of the download that holds the case files of all corpus folders."""

CORPORA: tuple[HeartsCorpus[Any], ...] = (
    CgmacrosCorpus(),
    CoswaraCorpus(),
    CoughvidCorpus(),
    HarespodCorpus(),
    VctkCorpus(),
)
"""The corpus folders of the release. Their order and the case order determine the task IDs."""


class HeartsConnector(
    BaseHuggingFaceConnector,
    hf_repo=REPO,
    source_revision=REVISION,
    source_files={CASES: "*/*/*.pkl"},
):
    """Cases are read from the pinned release. Their inputs are checked against the original datasets."""

    # The glucose tasks hold meal photographs.
    values_backend = ValuesBackend.ZARR

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """The cases of each corpus folder are added in benchmark order.

        Returns:
            The full benchmark. Each parent release records where the inputs of one corpus come from.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for corpus in CORPORA:
            alias = corpus.parent_alias
            corpus.add_cases_to_dataset(dataset, files[CASES], context.parents[alias], context.references[alias])
        return dataset


CONNECTOR = HeartsConnector
