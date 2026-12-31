"""Daily river discharge of the CAMELS-US gauges in the United States."""

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class CamelsUsForecastConnector(BaseCaravanForecastConnector, source="camels"):
    """Convert the CAMELS-US gauges of Caravan."""


CONNECTOR = CamelsUsForecastConnector
