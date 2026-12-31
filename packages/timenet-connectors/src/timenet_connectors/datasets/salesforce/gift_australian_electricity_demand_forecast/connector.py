"""Convert the half-hourly electricity demand of five Australian states into forecasting tasks."""

from collections.abc import Iterator
from dataclasses import replace

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


# The state attribute of each series in the Monash archive, https://zenodo.org/records/4659727.
_STATES = {
    "T1": "New South Wales",
    "T2": "Victoria",
    "T3": "Queensland",
    "T4": "South Australia",
    "T5": "Tasmania",
}

_TASMANIA_FAULTS = (
    slice(55440, 55462),  # 2005-03-01 00:00 to 10:30
    slice(56139, 56140),  # 2005-03-15 13:30
    slice(56226, 56230),  # 2005-03-17 09:00 to 10:30
)
"""The steps at which the source subtracts the industrial load of Tasmania from a total that is too low."""


class AustralianElectricityDemandForecastConnector(
    BaseGiftEvalForecastConnector, source_key="australian_electricity_demand"
):
    """Connector for the demand of five states. It removes 27 faulty values from the series of Tasmania."""

    TARGETS = (
        ForecastVariable(
            name="demand",
            spec=TimeSeriesSpec(
                spec_type="state_electricity_demand_less_industrial",
                name="Electricity demand without large industrial users",
                unit_value=ureg.megawatt,
                missing=MissingValues(
                    reason=MissingReason.NOT_RECORDED,
                    description="TimeNet removed 27 faulty values of March 2005 from the series of Tasmania.",
                ),
            ),
            description="the half-hourly electricity demand of one Australian state, without large industrial users",
        ),
    )
    # The horizon in the experiments of the Monash archive:
    # https://github.com/rakshitha123/TSForecasting/blob/master/experiments/fixed_horizon.R
    NATIVE_HORIZON = 336

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a state, without the faulty values of Tasmania.

        Args:
            row: One state of the source.

        Yields:
            The series.

        Raises:
            TimeNetConnectorError: If the state is unknown, or a negative demand is left.
        """
        if row.item_id not in _STATES:
            raise TimeNetConnectorError(f"{self.SOURCE_KEY}: unknown item {row.item_id}")
        state = _STATES[row.item_id]
        (demand,) = row.targets
        values = demand.to_numpy(zero_copy_only=False).copy()
        if state == "Tasmania":
            for fault in _TASMANIA_FAULTS:
                values[fault] = np.nan
        if (values < 0).any():
            raise TimeNetConnectorError(f"{self.SOURCE_KEY} item {row.item_id}: found a negative demand")
        # The clock of the Australian market operator has no daylight saving time.
        yield self.to_series(
            replace(row, targets=(pa.array(values),)), self.TARGETS, state=state, time_zone="UTC+10:00"
        )


CONNECTOR = AustralianElectricityDemandForecastConnector
