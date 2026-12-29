"""Daily river discharge of the CAMELS-GB gauges in Great Britain."""

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class CamelsGbForecastConnector(BaseCaravanForecastConnector, source="camelsgb"):
    """Convert the CAMELS-GB gauges of Caravan."""


CONNECTOR = CamelsGbForecastConnector
