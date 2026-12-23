"""Sensor records and original caption annotations from the SLIP pretraining release."""

from collections.abc import Callable, Iterable, Iterator, Mapping
import csv
from dataclasses import dataclass
from functools import lru_cache, partial
import hashlib
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector


_CAPTIONS = ("caption0", "caption1", "caption2", "caption3")
_MULTICHANNEL = {
    "Capture24": ("X-axis acceleration", "Y-axis acceleration", "Z-axis acceleration"),
    "mendeley": ("Galvanic Skin Response", "Electrocardiogram"),
    "ppg_ecg": ("Photoplethysmography", "Electrocardiogram"),
    "auditory": ("Left Hemisphere EEG", "Parietal Region EEG", "Occipital EEG"),
    "Phyatt": (
        "Frontal EEG",
        "Left EEG",
        "Occipital EEG",
        "Right EEG",
        "Galvanic Skin Response",
        "Photoplethysmography",
    ),
    "maus": ("Photoplethysmography", "Electrocardiogram", "Galvanic Skin Response"),
    "dalia": (
        "Accelerometer X-axis",
        "Accelerometer Y-axis",
        "Accelerometer Z-axis",
        "Photoplethysmography",
        "Galvanic Skin Response",
        "Electrocardiogram",
    ),
}
_SPEC = TimeSeriesSpec(spec_type="slip_series", name="SLIP sensor series", unit_value=None, dtype="float32")
_AXIS = OrdinalAxis()
_SIGNAL_COLUMN = "time_series"
_EXPECTED_RECORDS = 513_327


@dataclass(frozen=True)
class _Corpus:
    name: str
    domain: str
    rate: str
    source: str

    def annotations(self) -> list[Annotation]:
        facts = [Annotation("source_dataset", value=self.name), Annotation("domain", value=self.domain)]
        if self.rate != "-":
            facts.append(Annotation("source_rate", value=self.rate))
        if self.source != "-":
            facts.append(Annotation("source_reference", value=self.source))
        return facts


def _metadata(path: Path) -> dict[str, _Corpus]:
    corpora: dict[str, _Corpus] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        for index, row in enumerate(csv.DictReader(handle), start=2):
            values = [(row.get(key) or "").strip() for key in ("Dataset", "Domain", "Freq", "Source")]
            if not all(values):
                raise TimeNetConnectorError(f"{path}:{index}: missing SLIP metadata")
            corpus = _Corpus(*values)
            if corpus.name in corpora:
                raise TimeNetConnectorError(f"{path}:{index}: repeated dataset {corpus.name}")
            corpora[corpus.name] = corpus
    return corpora


def _verified_shards(files: Mapping[str, Path]) -> Iterator[Path]:
    # The hashes pin the exact rows excluded from this release, including the 96 Dalia windows.
    for name, digest in _CHECKSUMS.items():
        if name not in files or not files[name].is_file():
            raise TimeNetConnectorError(f"Missing SLIP file {name}")
        with files[name].open("rb") as handle:
            if hashlib.file_digest(handle, "sha256").hexdigest() != digest:
                raise TimeNetConnectorError(f"Unexpected content in SLIP file {name}")
        if name != "meta.csv":
            yield files[name]


def _group(shard: Path, group: int) -> pa.ChunkedArray:
    return pq.ParquetFile(shard).read_row_group(group, columns=[_SIGNAL_COLUMN]).column(0)


@dataclass(frozen=True, slots=True)
class _Window:
    load_group: Callable[[Path, int], pa.ChunkedArray]
    shard: Path
    group: int
    offset: int

    def channel(self, index: int) -> pa.Array:
        return self.load_group(self.shard, self.group)[self.offset][index].values


def _invalid_channel(values: pa.ListArray, name: str, location: str) -> bool:
    samples = values.flatten()
    if values.null_count or samples.null_count:
        raise TimeNetConnectorError(f"{location}: null in SLIP time series")
    numbers = samples.to_numpy()
    if np.isfinite(numbers).all():
        return False
    if name == "dalia":
        channels = [item.values.to_numpy() for item in values]
        if sum(np.isnan(x).all() for x in channels) == 1 and all(
            np.isnan(x).all() or np.isfinite(x).all() for x in channels
        ):
            return True
    raise TimeNetConnectorError(f"{location}: unexpected non-finite samples")


def _batch_records(
    batch: pa.RecordBatch, corpora: Mapping[str, _Corpus], first: _Window, start: int
) -> Iterator[Record]:
    names = batch.column("dataset").to_pylist()
    domains = batch.column("category").to_pylist()
    series = batch.column(_SIGNAL_COLUMN)
    if series.null_count:
        raise TimeNetConnectorError(f"{first.shard} at row {start}: null time series")
    captions = zip(*(batch.column(key).to_pylist() for key in _CAPTIONS), strict=True)
    for i, texts in enumerate(captions):
        name = names[i]
        if name == "ChatTS":
            continue
        location = f"{first.shard.name} row {start + i}"
        if name not in corpora or domains[i] != corpora[name].domain:
            raise TimeNetConnectorError(f"{location}: unknown SLIP source or domain for {name}")
        if not all(isinstance(text, str) and text.strip() for text in texts):
            raise TimeNetConnectorError(f"{location}: missing SLIP caption")
        labels = _MULTICHANNEL.get(name, (name,))
        values = series[i].values
        lengths = values.value_lengths().to_pylist()
        if len(lengths) != len(labels) or not lengths[0] or len(set(lengths)) != 1:
            raise TimeNetConnectorError(f"{location}: unexpected channel lengths {lengths} for {name}")
        if _invalid_channel(values, name, location):
            continue
        window = _Window(first.load_group, first.shard, first.group, first.offset + i)
        signals = tuple(
            Signal.from_loader(
                name=label, spec=_SPEC, time_axis=_AXIS, n_values=lengths[0], loader=partial(window.channel, j)
            )
            for j, label in enumerate(labels)
        )
        annotations = corpora[name].annotations()
        annotations.extend(Annotation(key, value=text) for key, text in zip(_CAPTIONS, texts, strict=True))
        yield Record(
            metadata={"source_record_id": f"{first.shard.stem}:{start + i}"},
            sources=(Source(name=name, signals=signals),),
            annotations=annotations,
        )


def _records(shards: Iterable[Path], corpora: Mapping[str, _Corpus]) -> Iterator[Record]:
    # Only the current row group is kept, and only for this conversion.
    load_group = lru_cache(maxsize=1)(_group)
    for shard in shards:
        reader = pq.ParquetFile(shard)
        start = 0
        for group in range(reader.num_row_groups):
            offset = 0
            for batch in reader.iter_batches(batch_size=2048, row_groups=[group]):
                first = _Window(load_group, shard, group, offset)
                yield from _batch_records(batch, corpora, first, start)
                offset += len(batch)
                start += len(batch)


_CHECKSUMS = {
    name: digest
    for digest, name in (
        line.split() for line in Path(__file__).with_name("checksums.sha256").read_text(encoding="ascii").splitlines()
    )
}


class SlipConnector(
    BaseHuggingFaceConnector,
    hf_repo="LeoChen085/SlipDataset",
    source_revision="e5e4871a9f376ff5377ed16c598e7a84a160664a",
    source_files={name: name for name in _CHECKSUMS},
):
    """Only captioned sensor records from SLIP pretraining are included."""

    def convert(self, raw_refs: Mapping[str, Path]) -> TimeFDataset:
        """Original captions are stored as annotations for use by downstream tasks.

        Returns:
            The curated corpus without evaluation records or tasks.

        Raises:
            TimeNetConnectorError: If the pinned corpus or retained record count changes.
        """
        shards = tuple(_verified_shards(raw_refs))
        dataset = TimeFDataset(metadata=self.metadata())
        for record in _records(shards, _metadata(raw_refs["meta.csv"])):
            dataset.add_record(record)
        if len(dataset.records) != _EXPECTED_RECORDS:
            raise TimeNetConnectorError(f"Expected {_EXPECTED_RECORDS} SLIP windows, found {len(dataset.records)}")
        return dataset


CONNECTOR = SlipConnector
