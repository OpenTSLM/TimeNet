"""Convert the hourly electricity use of five homes in Massachusetts into forecasting tasks."""

from collections.abc import Iterator
from dataclasses import replace
from datetime import datetime, timedelta

import numpy as np
import pyarrow as pa

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


# Each timestamp marks the end of an hour.
_SKIPPED_HOURS = (datetime(2014, 3, 9, 3), datetime(2015, 3, 8, 3), datetime(2016, 3, 13, 3))
"""The hours that do not exist, because daylight saving time starts. The source has interpolated values there."""
_DROPOUTS = {
    "HomeF": (
        datetime(2015, 10, 28, 7),
        datetime(2015, 10, 28, 8),
        *(datetime(2015, 11, 2, hour) for hour in range(14, 21)),
        datetime(2015, 11, 23, 13),
        datetime(2015, 11, 23, 14),
    )
}
"""The hours in which at least half of the original readings are a false zero, by home."""


class SmartHomeForecastConnector(BaseGiftEvalForecastConnector, source_key="smart"):
    """Connector for the electricity use of five homes. It removes 22 values that nobody measured."""

    TARGETS = (
        ForecastVariable(
            name="electricity_use",
            spec=TimeSeriesSpec(
                spec_type="home_electric_power_hourly_mean",
                name="Electricity use of a home",
                unit_value=ureg.kilowatt,
                missing=MissingValues(
                    reason=MissingReason.NOT_RECORDED,
                    description="The hour that is skipped when daylight saving time starts, or a dropout of the meter.",
                ),
            ),
            description="the hourly average electric power use that a meter recorded in one home",
        ),
    )

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a home, with nulls for skipped hours and dropouts.

        Args:
            row: One home of the source.

        Yields:
            The corrected series.
        """
        (power,) = row.targets
        values = power.to_numpy(zero_copy_only=False).copy()
        for hour in (*_SKIPPED_HOURS, *_DROPOUTS.get(row.item_id, ())):
            # Two of the homes start in 2016, after some of these hours.
            if hour >= row.start:
                values[(hour - row.start) // timedelta(hours=1)] = np.nan
        yield self.to_series(
            replace(row, targets=(pa.array(values),)),
            self.TARGETS,
            time_zone="America/New_York",
            timestamps_mark="end of hour",
        )


CONNECTOR = SmartHomeForecastConnector
