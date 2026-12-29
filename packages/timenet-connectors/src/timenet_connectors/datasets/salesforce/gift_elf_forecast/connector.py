"""Forecast the national electricity load of Panama, from the ELF source of GIFT-Eval Pretrain."""

from collections.abc import Iterator
from dataclasses import replace
from datetime import datetime, timedelta

import numpy as np
import pyarrow as pa

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_FIRST_INTERPOLATED = datetime(2019, 1, 20, 12)
_N_INTERPOLATED = 5
"""The source holds a straight line for these hours of a national blackout, not the measured load."""

_LOAD = ForecastVariable(
    name="load",
    spec=TimeSeriesSpec(
        spec_type="panama_national_electricity_load",
        name="National electricity load",
        unit_value=ureg.megawatt_hour,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description=(
                "The source has interpolated values instead of the measured load for five hours of a national "
                "blackout. They are removed."
            ),
        ),
    ),
    description="the hourly national electricity load of Panama",
)


class GiftElfForecastConnector(BaseGiftEvalForecastConnector, source_key="elf"):
    """Convert the hourly electricity load of Panama."""

    TARGETS = (_LOAD,)
    # One week, the horizon of Aguilar Madrid and Antonio (2021), https://doi.org/10.3390/info12020050.
    NATIVE_HORIZON = 168
    # From 2019-04-13 01:00, the start of the first of the 14 test weeks in the PDF file of the original data
    # (https://doi.org/10.17632/byx7sztj59.1), to the end of the series. The last 20% of the series, which is the
    # test period of the ProEnFo benchmark (arXiv:2307.07191v2), starts later.
    HELD_OUT_STEPS = 10_584

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series without the interpolated values of the blackout.

        Args:
            row: The only item of the source.

        Yields:
            The series.
        """
        series = self.to_series(row, self.TARGETS, time_zone="America/Panama")
        load = np.array(row.targets[0])
        first = (_FIRST_INTERPOLATED - row.start) // timedelta(hours=1)
        load[first : first + _N_INTERPOLATED] = np.nan
        yield replace(series, targets=((_LOAD, pa.array(load)),))


CONNECTOR = GiftElfForecastConnector
