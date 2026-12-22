"""Store a small original release and compose one HEARTS corpus from it, for the connector tests."""

from collections.abc import Generator, Iterable
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from timenet.dataset import Record, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.registry import LocalRegistry
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsConnector
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus


def store_original_release(
    registry: Path,
    corpus: HeartsCorpus[Any],
    records: Iterable[Record],
    *,
    values_backend: ValuesBackend = ValuesBackend.PARQUET,
) -> None:
    """The records are stored as the original release that the HEARTS card declares for the corpus."""
    card = HeartsConnector().metadata()
    release = card.parents[corpus.parent_alias]
    original = TimeFDataset(
        metadata=card.model_copy(
            update={"dataset_id": release.dataset_id, "dataset_version": release.version, "parents": {}}
        )
    )
    for record in records:
        original.add_record(record)
    store_dataset(original, registry, values_backend=values_backend)


@contextmanager
def corpus_composed_from_registry(corpus: HeartsCorpus[Any], registry: Path, cases: Path) -> Generator[TimeFDataset]:
    """The cases of one corpus are composed while the reader of its original release is open.

    The card of the dataset declares only the original release of this corpus, so that the
    registry needs no release of the other corpora.
    """
    card = HeartsConnector().metadata()
    alias = corpus.parent_alias
    card = card.model_copy(update={"parents": {alias: card.parents[alias]}})
    with open_parents(card, LocalRegistry(registry)) as context:
        dataset = TimeFDataset(metadata=card)
        corpus.add_cases_to_dataset(dataset, cases, context.parents[alias], context.references[alias])
        yield dataset
