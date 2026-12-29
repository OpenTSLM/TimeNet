"""Forecasting tasks from the hourly electric power use of one house in Sceaux, France."""

from collections.abc import Iterator
from dataclasses import dataclass, replace
from datetime import datetime, timedelta

import numpy as np
import pyarrow as pa

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_ACTIVE_POWER = ForecastVariable(
    name="global_active_power",
    spec=TimeSeriesSpec(
        spec_type="household_global_active_power",
        name="Household active power",
        unit_value=ureg.kilowatt,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The original data has no valid meter reading for that hour.",
        ),
    ),
    description="the hourly mean active power that one house near Paris draws, in kilowatts",
)


@dataclass(frozen=True)
class _Gap:
    """Consecutive hours without a valid reading in the original data."""

    first: datetime
    """The timestamp of the first hour in the release, which is the end of that hour."""
    hours: int


_GAPS = (
    # The original file has no reading in these hours. The release holds a straight line between the neighbors.
    _Gap(datetime(2007, 4, 28, 2), 61),
    _Gap(datetime(2007, 7, 15, 18), 1),
    _Gap(datetime(2009, 6, 13, 2), 54),
    _Gap(datetime(2009, 8, 13, 6), 14),
    _Gap(datetime(2010, 1, 12, 16), 52),
    _Gap(datetime(2010, 3, 20, 5), 33),
    _Gap(datetime(2010, 8, 17, 23), 119),
    _Gap(datetime(2010, 9, 25, 5), 87),
    # The clock skips 02:00 to 03:00 when summer time starts. The original file fills it with a copy of the next hour.
    _Gap(datetime(2007, 3, 25, 3), 1),
    _Gap(datetime(2008, 3, 30, 3), 1),
    _Gap(datetime(2009, 3, 29, 3), 1),
    _Gap(datetime(2010, 3, 28, 3), 1),
    # The original file repeats one reading of all seven meter columns for 400 minutes.
    _Gap(datetime(2008, 10, 6, 12), 5),
)


class SceauxForecastConnector(BaseGiftEvalForecastConnector, source_key="sceaux"):
    """Convert the hourly active power of one house, and set hours without a valid reading to missing."""

    TARGETS = (_ACTIVE_POWER,)
    # BuildingsBench (Emami et al. 2023, arXiv:2307.00142), which made the hourly series, predicts the next 24 hours.
    NATIVE_HORIZON = 24

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of the house, with missing values in the hours without a valid reading.

        Args:
            row: The house.

        Yields:
            The series.
        """
        series = self.to_series(row, self.TARGETS, time_zone="Europe/Paris", timestamps_mark="end of hour")
        ((variable, values),) = series.targets
        power = values.to_numpy(zero_copy_only=False).copy()
        for gap in _GAPS:
            first = (gap.first - row.start) // timedelta(hours=1)
            power[first : first + gap.hours] = np.nan
        yield replace(series, targets=((variable, pa.array(power)),))


CONNECTOR = SceauxForecastConnector
