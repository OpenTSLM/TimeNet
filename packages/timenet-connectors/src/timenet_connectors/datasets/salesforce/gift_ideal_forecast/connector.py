"""Forecasting tasks from the hourly mains electricity of the homes in the IDEAL Household Energy Dataset."""

from collections.abc import Iterator
from dataclasses import replace
from datetime import timedelta
import json
import lzma
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


GAPS_PATH = Path(__file__).with_name("gaps.json.xz")
"""The step ranges ``[start, stop)`` without a sensor reading, by item. ``generate_gaps.py`` writes this file."""

_APPARENT_POWER = TimeSeriesSpec(
    spec_type="household_mains_apparent_power",
    name="Mains apparent power (hourly mean)",
    unit_value=ureg.kilowatt,
    missing=MissingValues(
        reason=MissingReason.SENSOR_GAP,
        description="The IDEAL dataset holds no reading of the mains sensor for that hour.",
    ),
)


class IdealForecastConnector(BaseGiftEvalForecastConnector, source_key="ideal"):
    """Convert the 217 homes, with null in place of the values that were filled in for sensor gaps."""

    TARGETS = (
        ForecastVariable(
            name="mains_apparent_power",
            spec=_APPARENT_POWER,
            description=(
                "the hourly mean apparent power, in kilowatts, that one home in or near Edinburgh draws from the mains"
            ),
        ),
    )
    # BuildingsBench, which made these hourly series, evaluates forecasts of the next 24 hours:
    # https://arxiv.org/abs/2307.00142
    NATIVE_HORIZON = 24

    def __init__(self) -> None:
        super().__init__()
        self._gaps: dict[str, list[tuple[int, int]]] = json.loads(lzma.decompress(GAPS_PATH.read_bytes()))

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a home with its sensor gaps as null and the start of its first hour.

        Args:
            row: One home.

        Yields:
            The series.

        Raises:
            TimeNetConnectorError: If the gaps of the home are unknown.
        """
        if row.item_id not in self._gaps:
            raise TimeNetConnectorError(f"{GAPS_PATH.name} has no entry for {row.item_id}")
        (values,) = row.targets
        missing = np.zeros(len(values), dtype=bool)
        for start, stop in self._gaps[row.item_id]:
            missing[start:stop] = True
        observed = pa.array(values.to_numpy(zero_copy_only=False), mask=missing)
        # The source labels each mean with the end of its hour.
        row = replace(row, start=row.start - timedelta(hours=1), targets=(observed,))
        yield self.to_series(row, self.TARGETS, time_zone="UTC")


CONNECTOR = IdealForecastConnector
