"""Convert a local OpenMHC-XS release, the development subset of OpenMHC.

OpenMHC-XS has the full release's layout, so its connector is OpenMHC's with another variant. The
card beside this module gives its own id, revision and DOI.
"""

from typing import ClassVar

from timenet_connectors.datasets.openmhc.openmhc_daily.connector import OpenMhcDailyConnector


class OpenMhcXsDailyConnector(OpenMhcDailyConnector):
    """Build OpenMHC-XS from a local copy of the release."""

    VARIANT: ClassVar[str] = "xs"
    """The variant that the release marker must name."""


CONNECTOR = OpenMhcXsDailyConnector
