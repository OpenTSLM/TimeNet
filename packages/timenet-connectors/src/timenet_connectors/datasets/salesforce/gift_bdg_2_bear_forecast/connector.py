"""Forecast the hourly electricity use of campus buildings, from the Bear site of the Building Data Genome 2."""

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
"""The runs of hours without a value in the original data, where the release holds an invented value."""

_ELECTRICITY = ForecastVariable(
    name="electricity",
    spec=TimeSeriesSpec(
        spec_type="building_electricity_use",
        name="Electricity use",
        unit_value=ureg.kilowatt_hour,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description=(
                "The original data has no reading for this hour, or its authors removed a reading of exactly zero. "
                "The hour that the change to daylight saving time skips is also missing."
            ),
        ),
    ),
    description="the hourly electricity use of one building on a university campus in Berkeley, California",
)


class BDG2BearForecastConnector(BaseGiftEvalForecastConnector, source_key="bdg-2_bear"):
    """Convert the electricity meters of 91 buildings of the Bear site."""

    TARGETS = (_ELECTRICITY,)
    # BuildingsBench, which prepared these series, forecasts the next day: https://arxiv.org/abs/2307.00142
    NATIVE_HORIZON = 24

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a building, with the hours that have no original value set to missing.

        Args:
            row: One building. Its identifier has the form ``<site>_<primary use>_<name>``.

        Yields:
            The series.
        """
        site, primary_use, _ = row.item_id.split("_")
        series = self.to_series(row, self.TARGETS, site=site, primary_use=primary_use, time_zone="America/Los_Angeles")
        ((variable, values),) = series.targets
        readings = values.to_numpy(zero_copy_only=False).copy()
        for hours in _missing_hours()[row.item_id]:
            readings[hours] = np.nan
        yield replace(series, targets=((variable, pa.array(readings)),))


@cache
def _missing_hours() -> defaultdict[str, list[slice]]:
    """Return the step ranges without an original value, by item."""
    hours = defaultdict(list)
    with _MISSING_HOURS.open(newline="") as file:
        for line in csv.DictReader(file):
            first = int(line["first_step"])
            hours[line["item_id"]].append(slice(first, first + int(line["steps"])))
    return hours


CONNECTOR = BDG2BearForecastConnector
