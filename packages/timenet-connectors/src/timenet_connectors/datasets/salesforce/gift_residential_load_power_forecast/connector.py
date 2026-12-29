"""Forecasting tasks from the load power of households in Adelaide, minute by minute."""

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


_MISSING = MissingValues(
    reason=MissingReason.SENSOR_GAP,
    description="The original data has no row for that minute, for example because the telemetry connection failed.",
)


class ResidentialLoadPowerForecastConnector(BaseGiftEvalForecastConnector, source_key="residential_load_power"):
    """Convert the household load of the Residential Power and Battery Data by SwitchDin and Monash University.

    The original has the columns ``sum``, ``count``, ``min`` and ``max`` for the power readings of each
    minute. The release holds all of them except ``count``, in this order. A minute usually has six readings.
    """

    TARGETS = (
        ForecastVariable(
            name="load_power_sum",
            spec=TimeSeriesSpec(
                spec_type="household_load_power_minute_sum",
                name="Sum of load power readings per minute",
                unit_value=ureg.kilowatt,
                missing=_MISSING,
            ),
            description=(
                "the load power of one household in Adelaide, Australia, "
                "given as the sum of the power readings (usually six) in each minute"
            ),
        ),
        ForecastVariable(
            name="load_power_min",
            spec=TimeSeriesSpec(
                spec_type="household_load_power_minute_min",
                name="Minimum load power per minute",
                unit_value=ureg.kilowatt,
                missing=_MISSING,
            ),
            description="the lowest load power reading in each minute of one household in Adelaide, Australia",
        ),
        ForecastVariable(
            name="load_power_max",
            spec=TimeSeriesSpec(
                spec_type="household_load_power_minute_max",
                name="Maximum load power per minute",
                unit_value=ureg.kilowatt,
                missing=_MISSING,
            ),
            description="the highest load power reading in each minute of one household in Adelaide, Australia",
        ),
    )


CONNECTOR = ResidentialLoadPowerForecastConnector
