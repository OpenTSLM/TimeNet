"""Daily river discharge of the LamaH-CE gauges in Central Europe."""

from datetime import date

from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class LamahCeForecastConnector(BaseCaravanForecastConnector, source="lamah"):
    """Convert the LamaH-CE gauges of Caravan."""

    # The hourly source ends on 2017-12-31 in UTC. Its last hour is the only one of the next local day.
    LAST_DAY = date(2017, 12, 31)


CONNECTOR = LamahCeForecastConnector
