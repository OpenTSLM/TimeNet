"""Daily river discharge of the CAMELS-AUS gauges in Australia."""

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class CamelsAusForecastConnector(BaseCaravanForecastConnector, source="camelsaus"):
    """Convert the CAMELS-AUS gauges of Caravan."""


CONNECTOR = CamelsAusForecastConnector
