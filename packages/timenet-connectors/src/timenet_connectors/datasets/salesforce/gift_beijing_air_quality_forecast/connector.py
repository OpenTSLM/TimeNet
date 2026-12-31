"""Forecasting tasks from hourly air quality and weather at 12 monitoring stations in Beijing."""

from collections.abc import Iterator
import re

import pint

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_ITEM_ID = re.compile(r"PRSA_Data_([A-Za-z]+)_20130301-20170228")
"""The name of the original CSV file of a station, without its extension."""
_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description="The original files mark the value of this hour as NA and give no reason.",
)


def _pollutant(name: str, label: str) -> ForecastVariable:
    spec = TimeSeriesSpec(
        spec_type=f"{label.replace(' ', '_').replace('.', '_').lower()}_concentration",
        name=f"{label} concentration",
        unit_value=ureg.microgram / ureg.meter**3,
        missing=_MISSING,
    )
    return ForecastVariable(
        name=name,
        spec=spec,
        description=f"the hourly {label} concentration at one air quality monitoring station in Beijing",
    )


def _weather(name: str, spec_type: str, label: str, unit: pint.Unit) -> ForecastVariable:
    return ForecastVariable(
        name=name,
        spec=TimeSeriesSpec(spec_type=spec_type, name=label.capitalize(), unit_value=unit, missing=_MISSING),
        description=f"the hourly {label} at the weather station nearest to one air quality monitoring station in Beijing",
    )


class BeijingAirQualityForecastConnector(BaseGiftEvalForecastConnector, source_key="beijing_air_quality"):
    """Convert the 12 stations of the Beijing Multi-Site Air Quality dataset, with 11 variables each."""

    # The names, units and order of the numeric columns in https://archive.ics.uci.edu/dataset/501.
    # The release leaves out the wind direction, which is text.
    TARGETS = (
        _pollutant("PM2.5", "PM2.5"),
        _pollutant("PM10", "PM10"),
        _pollutant("SO2", "sulfur dioxide"),
        _pollutant("NO2", "nitrogen dioxide"),
        _pollutant("CO", "carbon monoxide"),
        _pollutant("O3", "ozone"),
        _weather("TEMP", "air_temperature", "air temperature", ureg.degree_Celsius),
        _weather("PRES", "air_pressure", "air pressure", ureg.hectopascal),
        _weather("DEWP", "dew_point_temperature", "dew point temperature", ureg.degree_Celsius),
        _weather("RAIN", "precipitation", "precipitation", ureg.millimeter),
        _weather("WSPM", "wind_speed", "wind speed", ureg.meter / ureg.second),
    )

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a row with the station name and the time zone in its metadata.

        Args:
            row: One item of the source.

        Yields:
            The series.

        Raises:
            TimeNetConnectorError: If the item ID does not name a station.
        """
        match = _ITEM_ID.fullmatch(row.item_id)
        if match is None:
            raise TimeNetConnectorError(f"{self.SOURCE_KEY}: the item ID {row.item_id!r} does not name a station")
        yield self.to_series(row, self.TARGETS, station=match[1], time_zone="Asia/Shanghai")


CONNECTOR = BeijingAirQualityForecastConnector
