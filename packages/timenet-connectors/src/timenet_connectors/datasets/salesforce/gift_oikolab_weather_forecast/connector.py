"""Forecasting tasks from eight hourly weather variables near Monash University in Clayton, Australia."""

from collections.abc import Iterator
from dataclasses import replace

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_PLACE = "near Monash University in Clayton, Australia"
_IRRADIANCE = ureg.watt / ureg.meter**2

_PRESSURE = ForecastVariable(
    name="mean_sea_level_pressure",
    spec=TimeSeriesSpec(
        spec_type="mean_sea_level_pressure",
        name="Mean sea level pressure",
        unit_value=ureg.pascal,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The source holds a wrong value for this hour, because high pressures overflowed its number format.",
        ),
    ),
    description=f"the hourly mean sea level pressure {_PLACE}",
)

# The release has only the item IDs. The names and the units are those of the Monash archive, which uses the same IDs
# (https://zenodo.org/records/5184708). The heights are those in https://docs.oikolab.com/parameters/.
_VARIABLES = {
    "T1": ForecastVariable(
        name="temperature",
        spec=TimeSeriesSpec(spec_type="air_temperature_2m", name="Air temperature", unit_value=ureg.degC),
        description=f"the hourly air temperature at 2 m above the ground {_PLACE}",
    ),
    "T2": ForecastVariable(
        name="dewpoint_temperature",
        spec=TimeSeriesSpec(spec_type="dewpoint_temperature_2m", name="Dewpoint temperature", unit_value=ureg.degC),
        description=f"the hourly dewpoint temperature at 2 m above the ground {_PLACE}",
    ),
    "T3": ForecastVariable(
        name="wind_speed",
        spec=TimeSeriesSpec(spec_type="wind_speed_10m", name="Wind speed", unit_value=ureg.meter / ureg.second),
        description=f"the hourly wind speed at 10 m above the ground {_PLACE}",
    ),
    "T4": _PRESSURE,
    "T5": ForecastVariable(
        name="relative_humidity",
        spec=TimeSeriesSpec(
            spec_type="relative_humidity_fraction", name="Relative humidity", unit_value=ureg.dimensionless
        ),
        description=f"the hourly relative humidity {_PLACE}, as a fraction where 1 means saturated air",
    ),
    "T6": ForecastVariable(
        name="surface_solar_radiation",
        spec=TimeSeriesSpec(
            spec_type="surface_solar_irradiance", name="Surface solar radiation", unit_value=_IRRADIANCE
        ),
        description=f"the hourly solar radiation that reaches a horizontal surface on the ground {_PLACE}",
    ),
    "T7": ForecastVariable(
        name="surface_thermal_radiation",
        spec=TimeSeriesSpec(
            spec_type="surface_thermal_irradiance", name="Surface thermal radiation", unit_value=_IRRADIANCE
        ),
        description=(f"the hourly thermal radiation from the atmosphere and clouds that reaches the ground {_PLACE}"),
    ),
    "T8": ForecastVariable(
        name="total_cloud_cover",
        spec=TimeSeriesSpec(
            spec_type="total_cloud_cover_fraction", name="Total cloud cover", unit_value=ureg.dimensionless
        ),
        description=f"the hourly total cloud cover {_PLACE}, as a fraction from 0 (clear) to 1 (overcast)",
    ),
}

_OVERFLOW_JUMP_PA = 800
"""A change of the pressure within one hour that only an overflow causes.

The largest other change in the source is 514 Pa, and the smallest at the edge of an overflow is 1,066 Pa.
"""


class OikolabWeatherForecastConnector(BaseGiftEvalForecastConnector, source_key="oikolab_weather"):
    """Convert eight hourly weather series of one place. Each item holds a different variable."""

    # The forecast horizon that the Monash archive lists for this source on the Hugging Face Hub:
    # https://huggingface.co/datasets/Monash-University/monash_tsf
    NATIVE_HORIZON = 48
    # The test split of the same page is the last 48 hours of each series.
    HELD_OUT_STEPS = 48

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a row with the variable of its item, and without overflowed pressures.

        Args:
            row: One item of the source.

        Yields:
            The series.

        Raises:
            TimeNetConnectorError: If the item is unknown.
        """
        variable = _VARIABLES.get(row.item_id)
        if variable is None:
            raise TimeNetConnectorError(f"{self.SOURCE_KEY}: no variable is known for the item {row.item_id}")
        if variable is _PRESSURE:
            row = replace(row, targets=tuple(remove_overflowed_pressures(values) for values in row.targets))
        yield self.to_series(row, (variable,), time_zone="UTC", location="Clayton, Victoria, Australia")


def remove_overflowed_pressures(pressures: pa.Array) -> pa.Array:
    """Replace pressures that overflowed the number format of the source with null.

    The source once stored pressures as 16-bit integers in steps of 0.1 Pa. Pressures above about 103,280 Pa
    wrapped around, which makes them 6,553.6 Pa too low. Some hours at the edges of such a period are only partly
    shifted, by 1,100 Pa or more. A period begins with a sudden drop and ends when sudden rises have made up for it.

    Args:
        pressures: The hourly pressures in pascal. The first one must be correct.

    Returns:
        The pressures, with null for each hour in such a period.
    """
    values = pressures.to_numpy(zero_copy_only=False)
    overflowed = np.zeros(len(values), dtype=bool)
    shift = 0.0
    for index, change in enumerate(np.diff(values.astype(np.float64)), start=1):
        if abs(change) > _OVERFLOW_JUMP_PA:
            shift += change
            if shift > -_OVERFLOW_JUMP_PA:
                shift = 0.0
        overflowed[index] = shift < 0
    return pa.array(values, mask=overflowed)


CONNECTOR = OikolabWeatherForecastConnector
