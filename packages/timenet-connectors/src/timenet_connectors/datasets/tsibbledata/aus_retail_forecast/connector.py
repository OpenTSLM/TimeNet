"""Forecasting tasks from the monthly retail turnover in Australian states."""

from collections.abc import Sequence

from typing_extensions import override

from timenet.types import TimeSeriesSpec
from timenet_connectors.bases.rdatasets import MONTHLY, BaseRdatasetsForecastConnector, Row
from timenet_connectors.sources.forecasting import ForecastVariable


_GROUPS = frozenset(
    {
        "Cafes, restaurants and takeaway food services",
        "Clothing, footwear and personal accessory retailing",
        "Food retailing",
        "Household goods retailing",
        "Other retailing",
    }
)
"""The industries that are the sum of other industries of the table."""
_INCOMPLETE_FOOD_RETAILING = frozenset({"Northern Territory", "Queensland", "Tasmania"})
"""The states without numbers for some parts of food retailing, in some or all months."""


class AusRetailForecastConnector(
    BaseRdatasetsForecastConnector,
    table="tsibbledata/aus_retail",
    sha256="82e57a40d6ad5853fb7ecd69b11c1f7197fbf044700e97697b068a222dc5140f",
):
    """Convert the monthly turnover of each retail industry and state."""

    KEYS = ("State", "Industry", "Series ID")
    TIME = "Month"
    CADENCE = MONTHLY
    VALUE = "Turnover"
    TARGET = ForecastVariable(
        name="turnover",
        spec=TimeSeriesSpec(
            spec_type="aus_monthly_retail_turnover",
            name="Monthly retail turnover in millions of Australian dollars",
            # There is no unit for currencies, so the name states it.
            unit_value=None,
        ),
        description=(
            "the monthly turnover of one retail industry in one Australian state or territory, in millions "
            "of Australian dollars"
        ),
    )
    # The first test month of the M4 series that match series of this table, such as M14213.
    HELD_OUT_FROM = "2004 Dec"

    @override
    def select(self, rows: Sequence[Row]) -> Sequence[Row]:
        """Leave out the groups of industries whose parts are all in the table.

        Args:
            rows: The rows of one series.

        Returns:
            The rows to convert.
        """
        industry, state = rows[0]["Industry"], rows[0]["State"]
        has_missing_parts = industry == "Food retailing" and state in _INCOMPLETE_FOOD_RETAILING
        return () if industry in _GROUPS and not has_missing_parts else rows


CONNECTOR = AusRetailForecastConnector
