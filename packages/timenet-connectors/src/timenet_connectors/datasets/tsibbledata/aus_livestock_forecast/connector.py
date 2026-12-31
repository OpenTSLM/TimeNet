"""Forecasting tasks from the monthly livestock slaughter in Australian states."""

from collections.abc import Sequence

from typing_extensions import override

from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.rdatasets import MONTHLY, BaseRdatasetsForecastConnector, Row
from timenet_connectors.sources.forecasting import ForecastVariable


_TERRITORIES = frozenset({"Australian Capital Territory", "Northern Territory"})
_ALL_CATTLE = "Cattle (excl. calves)"


class AusLivestockForecastConnector(
    BaseRdatasetsForecastConnector,
    table="tsibbledata/aus_livestock",
    sha256="b79082a9bba4e6aef97516e6dc98fff2556ce22c765a1c81ac08251e4c2f8557",
):
    """Convert the monthly number of slaughtered animals of each kind and state."""

    KEYS = ("Animal", "State")
    TIME = "Month"
    CADENCE = MONTHLY
    VALUE = "Count"
    TARGET = ForecastVariable(
        name="animals_slaughtered",
        spec=TimeSeriesSpec(
            spec_type="aus_monthly_livestock_slaughter",
            name="Monthly slaughtered animals",
            unit_value=ureg.dimensionless,
        ),
        description="the monthly number of slaughtered animals of one kind in one Australian state or territory",
    )
    # The first test month of the M4 series that equal series of this table, such as M30886.
    HELD_OUT_FROM = "2015 Mar"

    @override
    def select(self, rows: Sequence[Row]) -> Sequence[Row]:
        """Leave out the totals of all cattle, and the zeros at the end of the series of the two territories.

        Args:
            rows: The rows of one series.

        Returns:
            The rows to convert.
        """
        state = rows[0]["State"]
        # The source has no cows and heifers for the Australian Capital Territory, so its total has no parts to add up.
        if rows[0]["Animal"] == _ALL_CATTLE and state != "Australian Capital Territory":
            return ()
        if state in _TERRITORIES:
            last = max(index for index, row in enumerate(rows) if float(row[self.VALUE]) > 0)
            return rows[: last + 1]
        return rows


CONNECTOR = AusLivestockForecastConnector
