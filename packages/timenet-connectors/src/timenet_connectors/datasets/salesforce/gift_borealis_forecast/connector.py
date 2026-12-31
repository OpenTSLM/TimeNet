"""Forecasting tasks from the hourly electric power use of 15 homes in Waterloo, Ontario."""

from collections import defaultdict
from collections.abc import Iterator
import csv
from dataclasses import replace
from functools import cache
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_MISSING_HOURS = Path(__file__).parent / "missing_hours.csv"
"""The runs of hours without a reading in the original data, where the release holds an invented value."""

_POWER = ForecastVariable(
    name="power",
    spec=TimeSeriesSpec(
        spec_type="household_mains_real_power",
        name="Household power",
        unit_value=ureg.kilowatt,
        missing=MissingValues(
            reason=MissingReason.SENSOR_GAP,
            description=(
                "The original data has no reading for this hour. "
                "The hour that the change to daylight saving time skips is also missing."
            ),
        ),
    ),
    description="the hourly mean electric power that one home in Waterloo, Ontario, draws, in kilowatts",
)


class BorealisForecastConnector(BaseGiftEvalForecastConnector, source_key="borealis"):
    """Convert the hourly power of 15 homes, and set hours without an original reading to missing."""

    TARGETS = (_POWER,)
    # BuildingsBench, which made the hourly series, forecasts the next 24 hours: https://arxiv.org/abs/2307.00142
    NATIVE_HORIZON = 24

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a home, with the hours that have no original reading set to missing.

        Args:
            row: One home. Its identifier is the name of the original file, such as ``home2``.

        Yields:
            The series.
        """
        (power,) = row.targets
        values = power.to_numpy(zero_copy_only=False).copy()
        for hours in _missing_hours()[row.item_id]:
            values[hours] = np.nan
        yield self.to_series(
            replace(row, targets=(pa.array(values),)),
            self.TARGETS,
            time_zone="America/Toronto",
            timestamps_mark="end of hour",
        )


@cache
def _missing_hours() -> defaultdict[str, list[slice]]:
    """Return the step ranges without an original reading, by item."""
    hours = defaultdict(list)
    with _MISSING_HOURS.open(newline="") as file:
        for line in csv.DictReader(file):
            first = int(line["first_step"])
            hours[line["item_id"]].append(slice(first, first + int(line["steps"])))
    return hours


CONNECTOR = BorealisForecastConnector
