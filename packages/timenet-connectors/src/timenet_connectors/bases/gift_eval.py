"""A base for connectors that turn one source of GIFT-Eval Pretrain into forecasting tasks.

`GIFT-Eval Pretrain <https://huggingface.co/datasets/Salesforce/GiftEvalPretrain>`_ holds one folder per
source. All folders store one item per row: an identifier, a start, a pandas frequency, one or more target
channels, and in some sources past covariates. The release has no units, no channel names and
no time zones, so each connector describes its variables.
"""

from abc import ABC
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from typing import Any, ClassVar

import pyarrow as pa

from timenet.dataset import OrdinalAxis, RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types.clock import US_PER_S
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset


_SECONDS_PER_STEP = {
    "W": 7 * 86400,
    "D": 86400,
    "H": 3600,
    "30T": 1800,
    "15T": 900,
    "10T": 600,
    "T": 60,
    "4S": 4,
}
"""The fixed length of a step, by pandas frequency."""
_CALENDAR_FREQUENCIES = frozenset({"M", "MS"})
"""Frequencies whose steps have no fixed length."""


@dataclass(frozen=True)
class GiftEvalRow:
    """One item of a source, as the release stores it."""

    item_id: str
    start: datetime
    """The timestamp of the first step, without a time zone. Some sources label the start of a step, others its end."""
    frequency: str
    """A pandas frequency, such as ``30T``."""
    targets: tuple[pa.Array, ...]
    """The target channels, in their order."""
    past_covariates: tuple[pa.Array, ...]
    """The channels of ``past_feat_dynamic_real``, in their order. Empty if the source has none."""


class BaseGiftEvalForecastConnector(
    BaseHuggingFaceConnector,
    ABC,
    hf_repo="Salesforce/GiftEvalPretrain",
    source_revision="6830b624de7ed2b3d3e5b85bb6959d81dcc5d874",
    source_files={"shards": "*/data-*.arrow"},
):
    """Base class for connectors of one GIFT-Eval Pretrain source.

    Subclasses pass ``source_key``, the folder of the source, as a class keyword and set :attr:`TARGETS`.
    If the variables depend on the item, or if rows need a correction, subclasses override :meth:`series`::

        class SunspotConnector(BaseGiftEvalForecastConnector, source_key="sunspot_with_missing"):
            TARGETS = (ForecastVariable("sunspot_number", SPEC, "the daily total sunspot number"),)
    """

    SOURCE_KEY: ClassVar[str]
    """The folder of the source in the release."""
    TARGETS: ClassVar[Sequence[ForecastVariable]] = ()
    """The variable of each target channel, in the order of the release."""
    PAST_COVARIATES: ClassVar[Sequence[ForecastVariable]] = ()
    """The variable of each past covariate, in the order of the release."""
    NATIVE_HORIZON: ClassVar[int | None] = None
    """The forecast horizon that the authors of the source publish, in steps."""
    HELD_OUT_STEPS: ClassVar[int] = 0
    """The number of steps at the end of every series that a published evaluation predicts. They are not stored."""

    def __init_subclass__(cls, *, source_key: str, **kwargs: Any) -> None:
        cls.SOURCE_KEY = source_key
        # Some folders also hold cache-*.arrow files with a copy of the same rows.
        super().__init_subclass__(source_files={"shards": f"{source_key}/data-*.arrow"}, **kwargs)

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one Record per item and forecasting tasks for its targets.

        Args:
            files: The folder with the shards of the source.

        Returns:
            The dataset.
        """
        items = (
            item.without_last(self.HELD_OUT_STEPS) for row in self.rows(files["shards"]) for item in self.series(row)
        )
        return build_forecasting_dataset(self.metadata(), self.SOURCE_KEY, items, native_horizon=self.NATIVE_HORIZON)

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a row: one by default, or none to leave the row out.

        Args:
            row: One item of the source.

        Yields:
            The series.
        """
        yield self.to_series(row, self.TARGETS, self.PAST_COVARIATES)

    def to_series(
        self,
        row: GiftEvalRow,
        targets: Sequence[ForecastVariable],
        past_covariates: Sequence[ForecastVariable] = (),
        **metadata: str | int | float | bool | None,
    ) -> ForecastSeries:
        """Pair the channels of a row with their variables.

        Args:
            row: One item of the source.
            targets: The variable of each target channel.
            past_covariates: The variable of each past covariate.
            **metadata: Further details of the item for the Record, such as a station name.

        Returns:
            The series, with the start and the frequency of the release in its metadata.

        Raises:
            TimeNetConnectorError: If the number of variables differs from the number of channels.
        """
        expected = (len(targets), len(past_covariates))
        found = (len(row.targets), len(row.past_covariates))
        if expected != found:
            raise TimeNetConnectorError(
                f"{self.SOURCE_KEY} item {row.item_id}: the connector describes {expected} targets and covariates, "
                f"but the release has {found}"
            )
        return ForecastSeries(
            item_id=row.item_id,
            axis=_axis(row),
            targets=tuple(zip(targets, row.targets, strict=True)),
            past_covariates=tuple(zip(past_covariates, row.past_covariates, strict=True)),
            metadata={"start": row.start.isoformat(), "frequency": row.frequency, **metadata},
        )

    @staticmethod
    def rows(folder: Path) -> Iterator[GiftEvalRow]:
        """Read the shards of a source in order. The arrays stay memory-mapped.

        Args:
            folder: The folder with the shards.

        Yields:
            Each row.

        Raises:
            TimeNetConnectorError: If there is no shard, or a row lacks a field.
        """
        paths = sorted(folder.glob("data-*.arrow"))
        if not paths:
            raise TimeNetConnectorError(f"{folder} holds no data-*.arrow shard")
        for path in paths:
            for batch in pa.ipc.open_stream(pa.memory_map(str(path), "r")):
                for index in range(batch.num_rows):
                    fields = {name: batch.column(name)[index] for name in batch.schema.names}
                    empty = [name for name, value in fields.items() if not value.is_valid]
                    if empty:
                        raise TimeNetConnectorError(f"{path} row {index}: no value for {empty}")
                    covariates = fields.get("past_feat_dynamic_real")
                    yield GiftEvalRow(
                        item_id=fields["item_id"].as_py(),
                        start=fields["start"].as_py(),
                        frequency=fields["freq"].as_py(),
                        targets=_channels(fields["target"]),
                        past_covariates=() if covariates is None else _channels(covariates),
                    )


def _channels(value: pa.Scalar) -> tuple[pa.Array, ...]:
    """Return the channels of a list of values or of a list of channels."""
    values = value.values
    if pa.types.is_list(values.type):
        return tuple(channel.values for channel in values)
    return (values,)


def _axis(row: GiftEvalRow) -> RegularAxis | OrdinalAxis:
    """Return the axis for the frequency of a row. Calendar months have no fixed length, so they only have an order.

    Raises:
        TimeNetConnectorError: If the frequency is unknown.
    """
    if row.frequency in _CALENDAR_FREQUENCIES:
        return OrdinalAxis()
    if row.frequency not in _SECONDS_PER_STEP:
        raise TimeNetConnectorError(f"item {row.item_id}: unknown frequency {row.frequency!r}")
    return RegularAxis(period_us=Fraction(_SECONDS_PER_STEP[row.frequency] * US_PER_S))
