"""Forecasting tasks from the monthly criminal incidents in New South Wales."""

from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.rdatasets import MONTHLY, BaseRdatasetsForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


class NswOffencesForecastConnector(
    BaseRdatasetsForecastConnector,
    table="fpp3/nsw_offences",
    sha256="cd3b0e570439a74b89eae21170bb666509560dd8e1a45926f4c40c994c1265e4",
):
    """Convert the monthly number of recorded incidents of each offence type."""

    KEYS = ("Type",)
    TIME = "Month"
    CADENCE = MONTHLY
    VALUE = "Count"
    TARGET = ForecastVariable(
        name="incidents",
        spec=TimeSeriesSpec(
            spec_type="nsw_monthly_recorded_incidents",
            name="Monthly recorded criminal incidents",
            unit_value=ureg.dimensionless,
        ),
        description=(
            "the monthly number of criminal incidents of one type that the police recorded in New South "
            "Wales, Australia"
        ),
    )


CONNECTOR = NswOffencesForecastConnector
