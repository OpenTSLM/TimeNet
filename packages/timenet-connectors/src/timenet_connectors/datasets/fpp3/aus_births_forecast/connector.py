"""Forecasting tasks from the monthly births in Australian states."""

from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.rdatasets import MONTHLY, BaseRdatasetsForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


class AusBirthsForecastConnector(
    BaseRdatasetsForecastConnector,
    table="fpp3/aus_births",
    sha256="71e0e93554d0d78f372da84189d5ba684ec5e20eebf1472831fdc75572808e4e",
):
    """Convert the monthly number of births of each state and territory."""

    KEYS = ("State",)
    TIME = "Month"
    CADENCE = MONTHLY
    VALUE = "Births"
    TARGET = ForecastVariable(
        name="births",
        spec=TimeSeriesSpec(
            spec_type="aus_monthly_births",
            name="Monthly births",
            unit_value=ureg.dimensionless,
        ),
        description="the monthly number of births in one Australian state or territory",
    )


CONNECTOR = AusBirthsForecastConnector
