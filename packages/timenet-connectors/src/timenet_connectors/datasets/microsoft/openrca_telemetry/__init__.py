"""Daily telemetry from OpenRCA."""

from timenet_connectors.datasets.microsoft.openrca_telemetry.connector import (
    CONNECTOR as CONNECTOR,
    OpenRCATelemetryConnector as OpenRCATelemetryConnector,
)
from timenet_connectors.datasets.microsoft.openrca_telemetry.reader import iter_telemetry as iter_telemetry
