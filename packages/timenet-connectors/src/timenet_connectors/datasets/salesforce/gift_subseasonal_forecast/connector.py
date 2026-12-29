"""Convert 14-day temperature and precipitation of the contiguous United States into forecasting tasks."""

from collections.abc import Iterator

import pint

from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_WINDOW_DAYS = 14
"""The number of days that each value covers, starting with the day of its step."""


def _variable(name: str, unit: pint.Unit, title: str, measure: str) -> ForecastVariable:
    return ForecastVariable(
        name=name,
        spec=TimeSeriesSpec(
            spec_type=f"subseasonal_14_day_{name}",
            name=title,
            unit_value=unit,
        ),
        description=f"the {measure} in one grid cell of the contiguous United States, where the value of each day "
        f"covers the {_WINDOW_DAYS} days that start on that day",
    )


class SubseasonalForecastConnector(BaseGiftEvalForecastConnector, source_key="subseasonal"):
    """Connector for the weather of 862 grid cells, up to the test years of its authors."""

    # The release does not name its channels. This order comes from a comparison with the daily grids of NOAA.
    TARGETS = (
        _variable("total_precipitation", ureg.millimeter, "14-day total precipitation", "14-day total precipitation"),
        _variable(
            "mean_temperature",
            ureg.degC,
            "14-day mean temperature",
            "14-day average of the daily mean temperature at 2 meters",
        ),
        _variable(
            "minimum_temperature",
            ureg.degC,
            "14-day mean of the daily minimum temperature",
            "14-day average of the daily minimum temperature at 2 meters",
        ),
        _variable(
            "maximum_temperature",
            ureg.degC,
            "14-day mean of the daily maximum temperature",
            "14-day average of the daily maximum temperature at 2 meters",
        ),
    )

    # The authors test on 2011 to 2020 and recommend every complete year from 2011 as a test set (arXiv:2109.10399).
    # The last step that is kept is 2010-12-18, whose 14 days end on 2010-12-31.
    HELD_OUT_STEPS = 4795

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a grid cell, with its coordinates in the metadata.

        Args:
            row: One grid cell of the source.

        Yields:
            The series.
        """
        latitude, longitude = (float(part) for part in row.item_id.split("_"))
        yield self.to_series(row, self.TARGETS, latitude_deg_north=latitude, longitude_deg_east=longitude)


CONNECTOR = SubseasonalForecastConnector
