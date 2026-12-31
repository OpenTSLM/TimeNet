"""Forecasting tasks from the monthly series of the tourism forecasting competition."""

from timenet.types import TimeSeriesSpec
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


_TOURISM_DEMAND = TimeSeriesSpec(
    spec_type="tourism_competition_monthly_demand",
    name="Monthly tourism demand",
    # The authors publish the series under coded titles, without a measure or a unit.
    unit_value=None,
)


class TourismMonthlyForecastConnector(BaseGiftEvalForecastConnector, source_key="tourism_monthly"):
    """Convert the 366 monthly training series of the tourism forecasting competition."""

    TARGETS = (
        ForecastVariable(
            name="tourism_demand",
            spec=_TOURISM_DEMAND,
            description="one monthly tourism demand series from the tourism forecasting competition",
        ),
    )
    # Section 4 of Athanasopoulos et al. (2011): "the hold-out sample consisted of the 24 most recent observations".
    NATIVE_HORIZON = 24


CONNECTOR = TourismMonthlyForecastConnector
