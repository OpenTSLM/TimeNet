"""Hugging Face connector for the SLIP pretraining corpus (``leochen085/SlipDataset``).

Converts the 17 pretraining parquet shards (``data/train-00000-of-00017.parquet`` through
``data/train-00016-of-00017.parquet``) into a :class:`~timenet.dataset.TimeFDataset`.
Each row produces one :class:`~timenet.dataset.Record` whose channels preserve the raw
float32 ``(n_channels, n_timesteps)`` array, plus one caption :class:`~timenet.types.AnswerTask`
per non-empty caption variant (``caption0`` through ``caption3``) pointing at that single
record so signal bytes are never duplicated.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from pydantic import ConfigDict

from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeFValidationError
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec, ureg
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, ParquetDataReader


_NUM_SHARDS = 17
_SOURCE_FILES: dict[str, str] = {
    f"shard_{idx:02d}": f"data/train-{idx:05d}-of-{_NUM_SHARDS:05d}.parquet" for idx in range(_NUM_SHARDS)
}
_CAPTION_FIELDS: tuple[str, ...] = ("caption0", "caption1", "caption2", "caption3")

_AXIS = OrdinalAxis()
_SPEC = TimeSeriesSpec(
    spec_type="slip_sensor_channel",
    name="SLIP sensor channel",
    unit_value=ureg.dimensionless,
    dtype="float32",
)


class _SlipRow(DataRow):
    """One row of the SLIP pretraining parquet shards."""

    model_config = ConfigDict(extra="ignore")

    category: str
    dataset: str
    caption0: str
    caption1: str
    caption2: str
    caption3: str
    time_series: list[list[float]]


class SlipPretrainConnector(
    BaseHuggingFaceConnector,
    hf_repo="leochen085/SlipDataset",
    source_revision="e5e4871a9f376ff5377ed16c598e7a84a160664a",
    source_files=_SOURCE_FILES,
):
    """Connector for the 600K+ SLIP sensor-caption pretraining corpus."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one record per sensor sample and one caption task per caption variant.

        Args:
            files: Local paths to the downloaded parquet shards.

        Returns:
            The populated :class:`~timenet.dataset.TimeFDataset`.

        Raises:
            TimeFValidationError: If a row has an empty ``time_series`` channel list or no captions.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for shard_name, path in files.items():
            for row_index, row in enumerate(ParquetDataReader(path, _SlipRow).iter_rows()):
                if not row.time_series or any(len(ch) == 0 for ch in row.time_series):
                    raise TimeFValidationError(f"{shard_name} row {row_index}: empty time_series channel")

                signals = [
                    Signal.from_values(
                        channel_values,
                        spec=_SPEC,
                        name=f"c{channel_index}",
                        time_axis=_AXIS,
                    )
                    for channel_index, channel_values in enumerate(row.time_series)
                ]
                record = Record(
                    sources=[Source("SLIP sensor", signals=signals)],
                    annotations=[
                        Annotation("category", value=row.category),
                        Annotation("source_dataset", value=row.dataset),
                    ],
                    metadata={
                        "shard": shard_name,
                        "row_index": row_index,
                    },
                )
                dataset.add_record(record)

                captions = [
                    (field, text.strip()) for field in _CAPTION_FIELDS if (text := getattr(row, field)) and text.strip()
                ]
                if not captions:
                    raise TimeFValidationError(f"{shard_name} row {row_index}: no non-empty captions")

                dataset.add_tasks(
                    [
                        AnswerTask(
                            inputs=[record],
                            targets=caption_text,
                            split=Split.TRAIN,
                            metadata={"caption_variant": field_name},
                        )
                        for field_name, caption_text in captions
                    ]
                )
        return dataset


CONNECTOR = SlipPretrainConnector
