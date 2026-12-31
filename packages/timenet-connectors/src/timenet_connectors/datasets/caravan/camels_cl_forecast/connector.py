"""Daily river discharge of the CAMELS-CL gauges in Chile."""

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class CamelsClForecastConnector(BaseCaravanForecastConnector, source="camelscl"):
    """Convert the CAMELS-CL gauges of Caravan."""


CONNECTOR = CamelsClForecastConnector
