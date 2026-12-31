"""Daily river discharge of the CAMELS-BR gauges in Brazil."""

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class CamelsBrForecastConnector(BaseCaravanForecastConnector, source="camelsbr"):
    """Convert the CAMELS-BR gauges of Caravan."""


CONNECTOR = CamelsBrForecastConnector
