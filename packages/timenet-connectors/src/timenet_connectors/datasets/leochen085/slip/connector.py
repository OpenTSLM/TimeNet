"""TimeF conversion for the SLIP corpus and its eleven evaluation collections."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from fractions import Fraction
from itertools import chain, groupby
from pathlib import Path
from typing import TYPE_CHECKING

import pyarrow.parquet as pq

from timenet.connectors import BaseConnector
from timenet.dataset import OrdinalAxis, Record, RegularAxis, Source, TimeAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    InputModality,
    LabelSet,
    Split,
    TimeSeriesSpec,
    read_value,
)
from timenet_connectors.datasets.leochen085.slip.shards import SlipRow, iter_rows
from timenet_connectors.sources.huggingface_hub import hub_snapshot


if TYPE_CHECKING:
    from collections.abc import Iterator, Sequence

REPO = "LeoChen085/SlipDataset"
REVISION = "e5e4871a9f376ff5377ed16c598e7a84a160664a"

# The release keeps its pretraining corpus in data/ and each evaluation collection in a folder of
# its own. A folder's train-*.parquet shards are its train subset, and an evaluation folder's
# test-*.parquet shards are its test subset, which becomes the test split.
CORPUS = "data"
COLLECTIONS = (
    "AsphaltObstacles",
    "Beijing_AQI",
    "PPG_CVA",
    "PPG_DM",
    "PPG_HTN",
    "ptbxl",
    "sleepEDF",
    "studentlife",
    "uci_har",
    "wesad",
    "wisdm",
)
_SPLITS = {"train": Split.TRAIN, "test": Split.TEST}
_META = "meta.csv"
_SERIES = "time_series"  # the nested column of a corpus row: one inner list per signal
_WINDOW = "X"  # the nested column of a collection window: one inner list per channel
_CAPTION_COLUMNS = ("caption0", "caption1", "caption2", "caption3")
# meta.csv describes each corpus the rows were drawn from. Its Source and Freq cells remain annotations
# exactly as the release wrote them. Freq does not define the axis because the table can disagree with
# the released rows: it calls London Smart Meters hourly, while its rows retain half-hourly samples.
_CORPUS_COLUMNS = (("source_url", "Source"), ("source_rate", "Freq"))
_NOT_STATED = "-"  # what a meta.csv cell holds when the release states nothing
_EVALUATION_RATES_HZ: dict[str, int | Fraction] = {
    "AsphaltObstacles": 100,
    "Beijing_AQI": Fraction(1, 3600),
    "PPG_CVA": 65,
    "PPG_DM": 65,
    "PPG_HTN": 65,
    "ptbxl": 100,
    "sleepEDF": 100,
    "studentlife": Fraction(1, 60),
    "uci_har": 50,
    "wesad": 700,
    "wisdm": 30,
}

# The release states no unit for its values. It stores a corpus row as float32 and a window as float64.
SERIES = TimeSeriesSpec(spec_type="slip_series", name="SLIP sensor series", unit_value=None)
WINDOW = TimeSeriesSpec(spec_type="slip_eval_series", name="SLIP evaluation series", unit_value=None, dtype="float64")


@dataclass(frozen=True)
class SlipSource:
    """Paths to the downloaded corpus shards, evaluation shards, and metadata table."""

    corpus: tuple[Path, ...]  # the data/*.parquet shards, in path order
    collections: tuple[Path, ...]  # the shards of every evaluation folder, in path order
    meta_csv: Path  # the table describing the corpora the corpus rows were drawn from


class SlipConnector(BaseConnector[list[SlipSource]]):
    """Connector for the ``LeoChen085/SlipDataset`` release on Hugging Face."""

    async def download_async(self, cache_dir: Path) -> list[SlipSource]:  # ruff: ignore[no-self-use] - BaseConnector override
        """The corpus shards, evaluation shards, and ``meta.csv`` are fetched at the pinned revision.

        Returns:
            The paths needed for conversion.
        """
        patterns = (_META, *(f"{folder}/*.parquet" for folder in (CORPUS, *COLLECTIONS)))
        root = await hub_snapshot(REPO, REVISION, cache_dir, patterns)
        return [_discover_source(root)]

    def convert(self, raw_refs: list[SlipSource]) -> TimeFDataset:
        """Each pretraining row and evaluation window is stored as a separate record.

        Returns:
            The dataset with caption and classification tasks.
        """
        source = raw_refs[0]
        dataset = TimeFDataset(metadata=self.metadata())
        captioned_records = _add_corpus_records(dataset, source)
        classification_tasks = _add_evaluation_records(dataset, source)
        # The evaluation collections have few enough tasks to hold in memory. A dataset either streams
        # every task or holds every task, so they ride the much larger caption-task stream.
        dataset.set_task_stream(
            [AnswerTask, ClassificationTask],
            lambda: chain(_caption_tasks(captioned_records), classification_tasks),
        )
        return dataset


def _discover_source(root: Path) -> SlipSource:
    """The required source files are located under the downloaded release root.

    Returns:
        The paths to the shards and corpus metadata.

    Raises:
        TimeNetDownloadError: If pretraining or evaluation shards are missing.
    """
    corpus = tuple(sorted((root / CORPUS).glob("*.parquet")))
    collections = tuple(sorted(path for folder in COLLECTIONS for path in (root / folder).glob("*.parquet")))
    if not corpus or not collections:
        raise TimeNetDownloadError(f"{REPO!r} at {REVISION!r} returned no corpus or collection shards under {root}")
    return SlipSource(corpus=corpus, collections=collections, meta_csv=root / _META)


def _add_corpus_records(dataset: TimeFDataset, source: SlipSource) -> list[tuple[Record, Split]]:
    """Pretraining records are stored with caption and provenance annotations.

    Returns:
        The records paired with the split of their caption tasks.

    Raises:
        TimeNetConnectorError: If a row has no nonempty caption.
    """
    corpus_metadata = _read_corpus_metadata(source.meta_csv)
    captioned_records: list[tuple[Record, Split]] = []
    for _, split, record_id, row in _walk(source.corpus, _SERIES):
        if not any(isinstance(row.scalars[key], str) and row.scalars[key].strip() for key in _CAPTION_COLUMNS):
            raise TimeNetConnectorError(f"{record_id} has no non-empty caption")
        corpus_name = row.scalars["dataset"]
        # The pinned table names every corpus a shard row can hold.
        metadata = corpus_metadata[corpus_name]
        record = _record(record_id, corpus_name, row, SERIES, OrdinalAxis())
        dataset.add_record(record=record)
        record.add_annotations(_corpus_annotations(row, metadata))
        captioned_records.append((record, split))
    return captioned_records


def _corpus_annotations(row: SlipRow, metadata: dict[str, str]) -> list[Annotation]:
    """Pretraining captions and original dataset details are stored as record annotations."""
    annotations = [
        Annotation(key="source_dataset", value=row.scalars["dataset"]),
        Annotation(key="domain", value=row.scalars["category"]),
    ]
    for key, column in _CORPUS_COLUMNS:
        if metadata[column] != _NOT_STATED:
            annotations.append(Annotation(key=key, value=metadata[column]))
    for column in _CAPTION_COLUMNS:
        annotations.append(
            Annotation(
                key=column,
                value=row.scalars[column],
            )
        )
    return annotations


def _add_evaluation_records(dataset: TimeFDataset, source: SlipSource) -> list[ClassificationTask]:
    """Each labeled evaluation window is registered with its classification task."""
    # Each collection is evaluated against its own labels across all splits.
    label_sets = {}
    for folder, shards in groupby(source.collections, key=lambda path: path.parent.name):
        labels = dict.fromkeys(
            label
            for shard in shards
            for label in pq.ParquetFile(shard).read(columns=["text_label"]).column(0).unique().to_pylist()
        )
        label_sets[folder] = LabelSet(list(labels), annotations=[Annotation("name", value=folder)])
    classification_tasks: list[ClassificationTask] = []
    for folder, split, record_id, row in _walk(source.collections, _WINDOW):
        record = _record(record_id, folder, row, WINDOW, RegularAxis.from_rate_hz(_EVALUATION_RATES_HZ[folder]))
        dataset.add_record(record=record)
        record.add_annotations(_evaluation_annotations(folder, row))
        # The class is the text label, which is what SLIP's own zero-shot evaluation classifies by.
        classification_tasks.append(
            ClassificationTask(
                inputs=(record,),
                targets=(row.scalars["text_label"],),
                label_set=label_sets[folder],
                input_modalities=frozenset({InputModality.TIME_SERIES}),
                split=split,
            )
        )
    return classification_tasks


def _evaluation_annotations(folder: str, row: SlipRow) -> list[Annotation]:
    """The collection, label, retrieval template, and participant details are stored as annotations."""
    annotations = [
        Annotation(key="source_dataset", value=folder),
        # The prompt column is the sentence template SLIP fills with each class name for
        # zero-shot retrieval ("The subject is $label."), not a question put to a model.
        Annotation(key="label_template", value=row.scalars["prompt"]),
    ]
    # The class index of the linear-probe setup. wisdm has none, its label column repeats
    # the text label, and studentlife writes its indices as whole floats.
    label = row.scalars["label"]
    if not isinstance(label, str):
        annotations.append(Annotation(key="label", value=int(label)))
    # sleepEDF and studentlife hold text ids and wisdm holds numbers; one key needs one type.
    if (participant := row.scalars.get("participant_id")) is not None:
        annotations.append(Annotation(key="participant_id", value=str(participant)))
    return annotations


def _walk(shards: Sequence[Path], column: str) -> Iterator[tuple[str, Split, str, SlipRow]]:
    """Rows are read in shard order and numbered within each folder and subset.

    Args:
        shards: Parquet files in path order.
        column: The nested column that contains the signal values.

    Yields:
        Rows with their collection folders, splits, and record IDs.
    """
    for (folder, subset), group in groupby(shards, key=_folder_and_subset):
        rows = chain.from_iterable(iter_rows(shard, column) for shard in group)
        for index, row in enumerate(rows):
            yield folder, _SPLITS[subset], f"slip-{folder}-{subset}-{index:06d}", row


def _folder_and_subset(shard: Path) -> tuple[str, str]:
    """The collection folder and subset prefix are read from the shard path."""
    return shard.parent.name, shard.stem.split("-", maxsplit=1)[0]


def _record(record_id: str, dataset_name: str, row: SlipRow, spec: TimeSeriesSpec, time_axis: TimeAxis) -> Record:
    """Each row is stored with its original dataset as the signal source.

    Returns:
        The record containing the row's channels.

    Raises:
        TimeNetConnectorError: If there are no channels or a channel is empty.
    """
    if not row.lengths or not all(row.lengths):
        raise TimeNetConnectorError(f"{record_id} has an empty time series")
    return Record(
        metadata={"source_record_id": record_id},
        sources=(
            Source(
                name=dataset_name,
                signals=row.signals(spec=spec, time_axis=time_axis),
            ),
        ),
    )


def _read_corpus_metadata(path: Path) -> dict[str, dict[str, str]]:
    """Metadata from ``meta.csv`` is indexed by the dataset name used in the shards."""
    with path.open(encoding="utf-8", newline="") as handle:
        rows = ({column: cell.strip() for column, cell in row.items()} for row in csv.DictReader(handle))
        return {row["Dataset"]: row for row in rows}


def _caption_tasks(captioned: Sequence[tuple[Record, Split]]) -> Iterator[AnswerTask]:
    """Caption tasks reference the captions already stored on each record.

    Yields:
        One task per distinct caption of each record, in the order of the caption columns.
    """
    for record, split in captioned:
        distinct: dict[object, Annotation] = {}
        for annotation in record.annotations:
            if annotation.key in _CAPTION_COLUMNS:
                text = read_value(annotation.value)
                if isinstance(text, str) and text.strip():
                    distinct.setdefault(text, annotation)
        for caption in distinct.values():
            yield AnswerTask(
                inputs=(record,),
                target_annotations=(caption,),
                input_modalities=frozenset({InputModality.TIME_SERIES}),
                split=split,
            )


CONNECTOR = SlipConnector
