"""Sensor windows of the SLIP pretraining release are curated by Aionic and keep their original captions."""

from collections import Counter
from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache, partial
import logging
from pathlib import Path
from typing import Annotated

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
from pydantic import ConfigDict, Field

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import CsvDataReader, DataRow, ParquetDataReader


_LOGGER = logging.getLogger(__name__)

_ACCELEROMETER = TimeSeriesSpec(spec_type="accelerometer", name="Accelerometer", unit_value=None, dtype="float32")
_ECG = TimeSeriesSpec(spec_type="ecg", name="ECG", unit_value=None, dtype="float32")
_EEG = TimeSeriesSpec(spec_type="eeg", name="EEG", unit_value=None, dtype="float32")
_GSR = TimeSeriesSpec(spec_type="gsr", name="GSR", unit_value=None, dtype="float32")
_PPG = TimeSeriesSpec(spec_type="ppg", name="PPG", unit_value=None, dtype="float32")
_UNSPECIFIED = TimeSeriesSpec(spec_type="slip_series", name="SLIP sensor series", unit_value=None, dtype="float32")


@dataclass(frozen=True)
class _Layout:
    """The time axis of a source, and its channels in the order of the release."""

    time_axis: TimeAxis
    channels: Mapping[str, TimeSeriesSpec]


_SAMPLE_ORDER = OrdinalAxis()
# The channels have the names that the original captions use. A sampling rate is set only where the
# signals agree with the reported rate: heart rates are plausible at 65 Hz in dalia, maus and ppg_ecg,
# and Capture24 has a walking cadence of 1.75 Hz at 30 Hz. At 65 Hz, the median heart rate would be
# 35 beats per minute in mendeley and 31 in Phyatt. The signals of auditory cannot confirm the rate.
_MULTICHANNEL_LAYOUTS = {
    "Capture24": _Layout(
        RegularAxis.from_rate_hz(30),
        {
            "X-axis acceleration": _ACCELEROMETER,
            "Y-axis acceleration": _ACCELEROMETER,
            "Z-axis acceleration": _ACCELEROMETER,
        },
    ),
    "Phyatt": _Layout(
        _SAMPLE_ORDER,
        {
            "Electroencephalography (Frontal)": _EEG,
            "Electroencephalography (Left)": _EEG,
            "Electroencephalography (Occipital)": _EEG,
            "Electroencephalography (Right)": _EEG,
            "Galvanic Skin Response": _GSR,
            "Photoplethysmography": _PPG,
        },
    ),
    "auditory": _Layout(
        _SAMPLE_ORDER,
        {
            "Left Hemisphere Electroencephalography": _EEG,
            "Parietal Region Electroencephalography": _EEG,
            "Occipital Electroencephalography": _EEG,
        },
    ),
    "dalia": _Layout(
        RegularAxis.from_rate_hz(65),
        {
            "Accelerometer X-axis": _ACCELEROMETER,
            "Accelerometer Y-axis": _ACCELEROMETER,
            "Accelerometer Z-axis": _ACCELEROMETER,
            "Photoplethysmography": _PPG,
            "Galvanic Skin Response": _GSR,
            "Electrocardiogram": _ECG,
        },
    ),
    "maus": _Layout(
        RegularAxis.from_rate_hz(65),
        {"Photoplethysmography": _PPG, "Electrocardiogram": _ECG, "Galvanic Skin Response": _GSR},
    ),
    "mendeley": _Layout(_SAMPLE_ORDER, {"Galvanic Skin Response": _GSR, "Electrocardiogram": _ECG}),
    "ppg_ecg": _Layout(RegularAxis.from_rate_hz(65), {"Photoplethysmography": _PPG, "Electrocardiogram": _ECG}),
}


class Exclusion(Enum):
    """The reason for which a row of the release gets no record. The rules are applied in this order."""

    ANSWERS_A_MISSING_QUESTION = "answers_a_missing_question"
    """The row comes from ChatTS. Its captions answer questions that the release does not contain."""
    HAS_A_MISSING_CHANNEL = "has_a_missing_channel"
    """All samples of at least one channel are NaN."""
    HAS_ONLY_ZEROS = "has_only_zeros"
    """All samples of all channels are zero."""


_EXPECTED_RECORDS = 513_279
_EXPECTED_EXCLUSIONS = {
    Exclusion.ANSWERS_A_MISSING_QUESTION: 105_085,
    Exclusion.HAS_A_MISSING_CHANNEL: 96,
    Exclusion.HAS_ONLY_ZEROS: 48,
}


class _SourceRow(DataRow):
    """One source in the metadata table of the authors. A dash denotes an unspecified value."""

    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    name: str = Field(alias="Dataset", min_length=1)
    domain: str = Field(alias="Domain", min_length=1)
    rate: str = Field(alias="Freq", min_length=1)
    reference: str = Field(alias="Source", min_length=1)

    def annotations(self) -> list[Annotation]:
        facts = [Annotation("source_dataset", value=self.name), Annotation("domain", value=self.domain)]
        if self.rate != "-":
            facts.append(Annotation("source_rate", value=self.rate))
        if self.reference != "-":
            facts.append(Annotation("source_reference", value=self.reference))
        return facts


_Caption = Annotated[str, Field(pattern=r"\S")]


class _WindowRow(DataRow):
    """The text columns of one window."""

    dataset: str
    category: str
    caption0: _Caption
    caption1: _Caption
    caption2: _Caption
    caption3: _Caption

    def annotations(self) -> list[Annotation]:
        return [
            Annotation("caption0", value=self.caption0),
            Annotation("caption1", value=self.caption1),
            Annotation("caption2", value=self.caption2),
            Annotation("caption3", value=self.caption3),
        ]


@dataclass(frozen=True, slots=True)
class _StoredWindow:
    """The place of the samples of one window. They are read again when a signal is loaded."""

    read_row_group: Callable[[Path, int], pa.ChunkedArray]
    shard: Path
    row_group: int
    row: int

    def load_channels(self) -> pa.ListArray:
        return self.read_row_group(self.shard, self.row_group)[self.row].values

    def load_channel(self, index: int) -> pa.Array:
        return self.load_channels()[index].values


def _read_samples_of_row_group(shard: Path, row_group: int) -> pa.ChunkedArray:
    with pq.ParquetFile(shard) as file:
        return file.read_row_group(row_group, columns=["time_series"]).column(0)


def _iter_stored_windows(shards: list[Path]) -> Iterator[_StoredWindow]:
    # The release does not fit in memory. Only the row group that was read last is kept, and it is
    # released together with the signals.
    read_row_group = lru_cache(maxsize=1)(_read_samples_of_row_group)
    for shard in shards:
        with pq.ParquetFile(shard) as file:
            sizes = [file.metadata.row_group(index).num_rows for index in range(file.num_row_groups)]
        for row_group, size in enumerate(sizes):
            for row in range(size):
                yield _StoredWindow(read_row_group, shard, row_group, row)


def _iter_texts(shards: list[Path]) -> Iterator[tuple[str, _WindowRow]]:
    """Yield the texts of each window with its record ID, such as ``train-00000-of-00017:0``."""
    for shard in shards:
        rows = ParquetDataReader(shard, _WindowRow, selected_columns=list(_WindowRow.model_fields)).iter_rows()
        for index, row in enumerate(rows):
            yield f"{shard.stem}:{index}", row


def _read_channels(window: _StoredWindow, n_channels: int, record_id: str) -> list[np.ndarray]:
    values = window.load_channels()
    if values is None or values.null_count or values.flatten().null_count:
        raise TimeNetConnectorError(f"{record_id}: null in the time series")
    channels = [channel.values.to_numpy() for channel in values]
    lengths = [len(channel) for channel in channels]
    if len(lengths) != n_channels or len(set(lengths)) != 1 or not lengths[0]:
        raise TimeNetConnectorError(f"{record_id}: expected {n_channels} channels of one length, got {lengths}")
    return channels


def _find_reason_for_exclusion(channels: list[np.ndarray], record_id: str) -> Exclusion | None:
    with_gaps = [channel for channel in channels if not np.isfinite(channel).all()]
    if not all(np.isnan(channel).all() for channel in with_gaps):
        raise TimeNetConnectorError(f"{record_id}: a channel has some samples that are not finite")
    if with_gaps:
        return Exclusion.HAS_A_MISSING_CHANNEL
    if not any(channel.any() for channel in channels):
        return Exclusion.HAS_ONLY_ZEROS
    return None


def _lazy_signals(window: _StoredWindow, layout: _Layout, n_values: int) -> list[Signal]:
    return [
        Signal.from_loader(
            name=name,
            spec=spec,
            time_axis=layout.time_axis,
            n_values=n_values,
            loader=partial(window.load_channel, index),
        )
        for index, (name, spec) in enumerate(layout.channels.items())
    ]


class SlipConnector(
    BaseHuggingFaceConnector,
    hf_repo="LeoChen085/SlipDataset",
    source_revision="e5e4871a9f376ff5377ed16c598e7a84a160664a",
    # The evaluation collections of the release are not downloaded.
    source_files={"meta": "meta.csv", "shards": "data/train-*.parquet"},
):
    """Only captioned sensor windows from SLIP pretraining are included."""

    def convert(self, raw_refs: Mapping[str, Path]) -> TimeFDataset:
        """Each window becomes one record. The number of excluded rows is logged for each reason.

        Returns:
            The curated corpus without evaluation records or tasks.

        Raises:
            TimeNetConnectorError: If a row is malformed, or if the number of records or of excluded
                rows differs from the pinned release.
        """
        sources = {row.name: row for row in CsvDataReader(raw_refs["meta"], _SourceRow).iter_rows()}
        shards = sorted(raw_refs["shards"].glob("train-*.parquet"))
        excluded: Counter[Exclusion] = Counter()
        dataset = TimeFDataset(metadata=self.metadata())
        for window, (record_id, texts) in zip(_iter_stored_windows(shards), _iter_texts(shards), strict=True):
            if texts.dataset == "ChatTS":
                excluded[Exclusion.ANSWERS_A_MISSING_QUESTION] += 1
                continue
            source = sources.get(texts.dataset)
            if source is None or source.domain != texts.category:
                raise TimeNetConnectorError(f"{record_id}: meta.csv has no {texts.dataset} in {texts.category}")
            layout = _MULTICHANNEL_LAYOUTS.get(source.name) or _Layout(_SAMPLE_ORDER, {source.name: _UNSPECIFIED})
            channels = _read_channels(window, len(layout.channels), record_id)
            reason = _find_reason_for_exclusion(channels, record_id)
            if reason is not None:
                excluded[reason] += 1
                continue
            dataset.add_record(
                Record(
                    metadata={"source_record_id": record_id},
                    sources=[Source(name=source.name, signals=_lazy_signals(window, layout, len(channels[0])))],
                    annotations=[*source.annotations(), *texts.annotations()],
                )
            )
        counts = ", ".join(f"{reason.value}={excluded[reason]}" for reason in Exclusion)
        _LOGGER.warning("SLIP: %d windows are kept. Excluded rows: %s", len(dataset.records), counts)
        if len(dataset.records) != _EXPECTED_RECORDS or excluded != _EXPECTED_EXCLUSIONS:
            raise TimeNetConnectorError(
                f"Expected {_EXPECTED_RECORDS} SLIP windows and the exclusions {_EXPECTED_EXCLUSIONS}, "
                f"got {len(dataset.records)} and {dict(excluded)}"
            )
        return dataset


CONNECTOR = SlipConnector
