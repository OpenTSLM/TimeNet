"""Forecast the electricity load of one city, from the covid19_energy source of GIFT-Eval Pretrain."""

from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


_LOAD = ForecastVariable(
    name="load",
    spec=TimeSeriesSpec(
        spec_type="city_electricity_load",
        name="City electricity load",
        unit_value=ureg.kilowatt,
    ),
    description="the hourly total electricity load of a metropolitan area",
)


class GiftCovid19EnergyForecastConnector(BaseGiftEvalForecastConnector, source_key="covid19_energy"):
    """Convert the hourly electricity load of one city, with six weather observations as past covariates."""

    TARGETS = (_LOAD,)
    PAST_COVARIATES = (
        ForecastVariable(
            name="air_pressure",
            # The competition labels this column kPa, but values near 1010 are hectopascals.
            spec=TimeSeriesSpec(spec_type="air_pressure", name="Air pressure", unit_value=ureg.hectopascal),
            description="the hourly air pressure in a metropolitan area",
        ),
        ForecastVariable(
            name="cloud_cover",
            spec=TimeSeriesSpec(spec_type="cloud_cover", name="Cloud cover", unit_value=ureg.percent),
            description="the hourly cloud cover in a metropolitan area",
        ),
        ForecastVariable(
            name="humidity",
            spec=TimeSeriesSpec(spec_type="humidity", name="Humidity", unit_value=ureg.percent),
            description="the hourly humidity in a metropolitan area",
        ),
        ForecastVariable(
            name="temperature",
            spec=TimeSeriesSpec(spec_type="air_temperature", name="Temperature", unit_value=ureg.degree_Celsius),
            description="the hourly temperature in a metropolitan area",
        ),
        ForecastVariable(
            name="wind_direction",
            spec=TimeSeriesSpec(spec_type="wind_direction", name="Wind direction", unit_value=ureg.degree),
            description="the hourly wind direction in a metropolitan area",
        ),
        ForecastVariable(
            name="wind_speed",
            spec=TimeSeriesSpec(spec_type="wind_speed", name="Wind speed", unit_value=ureg.kilometer / ureg.hour),
            description="the hourly wind speed in a metropolitan area",
        ),
    )
    # The competition asks for the 24 hours of the next day:
    # Farrokhabadi et al. (2022), https://doi.org/10.1109/OAJPE.2022.3161101.
    NATIVE_HORIZON = 24
    # The test part of the ProEnFo benchmark (arXiv:2307.07191), which uses the same 31,912 hours. Its code drops the
    # first 24 hours (lags) and the last 23 (lookahead), trains on the first floor(0.8 * 31,865) = 25,492 rows, and
    # skips 23 test rows. The first hour that only the test part predicts is therefore step 24 + 25,492 + 23 = 25,539:
    # https://github.com/Leo-VK/EnFoAV/blob/7522a42cfbd6ecca57a82f3b7208d3d9cd881f40/preprocessing/data_split.py
    # The code of 2023 drops 168 hours at the start and none at the end. Its test part is the last 6,349 hours.
    HELD_OUT_STEPS = 31_912 - 25_539


CONNECTOR = GiftCovid19EnergyForecastConnector
