"""Forecasting tasks from the power output of 134 wind turbines, the data of the Baidu KDD Cup 2022."""

from collections.abc import Iterator
from datetime import datetime

import pint

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description="The control system of the wind farm has no reading of this turbine for that time.",
)
_RELEASE_DAY_1 = datetime(2020, 1, 1)
"""The date that the release gives to day 1. The competition file numbers the days and has no dates."""
_DAY_1 = datetime(2020, 5, 1)
"""The date of day 1 in the later release of the same data with dates, in China Standard Time (UTC+08:00)."""


def _variable(name: str, title: str, unit: pint.Unit, description: str) -> ForecastVariable:
    """Describe one reading of a turbine.

    Args:
        name: The name of the Signal. It also ends the spec type.
        title: The display name of the reading.
        unit: The unit of the reading.
        description: What the reading measures, as the end of a forecasting question.

    Returns:
        The variable.
    """
    return ForecastVariable(
        name=name,
        spec=TimeSeriesSpec(spec_type=f"wind_turbine_{name}", name=title, unit_value=unit, missing=_MISSING),
        description=description,
    )


class KDD2022ForecastConnector(BaseGiftEvalForecastConnector, source_key="kdd2022"):
    """Connector for ``salesforce/gift-kdd2022-forecast``."""

    TARGETS = (
        _variable(
            "active_power",
            "Wind turbine active power",
            ureg.kilowatt,
            "the active power that one wind turbine generates, in kilowatts, averaged over 10 minutes",
        ),
    )
    # The columns Wspd, Wdir, Etmp, Itmp, Ndir, Pab1, Pab2, Pab3 and Prtv of the competition file, in its order.
    PAST_COVARIATES = (
        _variable("wind_speed", "Wind speed", ureg.meter / ureg.second, "the wind speed at the turbine"),
        _variable(
            "relative_wind_direction",
            "Wind direction relative to the nacelle",
            ureg.degree,
            "the angle between the wind and the nacelle of the turbine",
        ),
        _variable("outside_temperature", "Outside temperature", ureg.degC, "the temperature around the turbine"),
        _variable("nacelle_temperature", "Nacelle temperature", ureg.degC, "the temperature inside the nacelle"),
        _variable("nacelle_direction", "Nacelle direction", ureg.degree, "the yaw angle of the nacelle"),
        _variable("blade_1_pitch", "Pitch angle of blade 1", ureg.degree, "the pitch angle of blade 1"),
        _variable("blade_2_pitch", "Pitch angle of blade 2", ureg.degree, "the pitch angle of blade 2"),
        _variable("blade_3_pitch", "Pitch angle of blade 3", ureg.degree, "the pitch angle of blade 3"),
        # The authors give reactive power in kW, not in kvar.
        _variable("reactive_power", "Reactive power", ureg.kilowatt, "the reactive power of the turbine"),
    )
    # The competition asks for the next 48 hours (Zhou et al. 2022, arXiv:2208.04360, section 4).
    NATIVE_HORIZON = 288
    # FEV-Bench tests on the last 2,880 steps (kdd_cup_2022_10T) and on 30-minute means that start 3 steps earlier
    # (kdd_cup_2022_30T): https://github.com/autogluon/fev/blob/main/benchmarks/fev_bench/tasks.yaml. 21 full days
    # cover both. All turbines miss the reading at 00:00 on 11 December 2020, the first of these days, so a shorter
    # cut would leave no complete 48 hours at the end of the series.
    HELD_OUT_STEPS = 21 * 144

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of a row with its real start and its time zone.

        Args:
            row: One turbine.

        Yields:
            The series.
        """
        start = _DAY_1 + (row.start - _RELEASE_DAY_1)
        yield self.to_series(row, self.TARGETS, self.PAST_COVARIATES, start=start.isoformat(), time_zone="UTC+08:00")


CONNECTOR = KDD2022ForecastConnector
