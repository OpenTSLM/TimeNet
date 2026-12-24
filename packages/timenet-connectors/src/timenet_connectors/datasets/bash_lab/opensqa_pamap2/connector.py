"""The PAMAP2 questions in OpenSQA are kept in a separate, opt-in release."""

from timenet_connectors.datasets.bash_lab.opensqa.connector import PAMAP2_FILES, OpenSqaConnector


class OpenSqaPamap2Connector(OpenSqaConnector, source_files=PAMAP2_FILES):
    """Only PAMAP2 records are inherited from SensorCaps. The source text is preserved."""


CONNECTOR = OpenSqaPamap2Connector
