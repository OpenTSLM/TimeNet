"""The TimeSeriesExam connector and the original authors' baseline prompt renderer."""

from timenet_connectors.datasets.autonlab.timeseriesexam1.connector import (
    CONNECTOR as CONNECTOR,
    TimeSeriesExam1Connector as TimeSeriesExam1Connector,
)
from timenet_connectors.datasets.autonlab.timeseriesexam1.prompt_renderer import (
    ExamplePlacement as ExamplePlacement,
    TimeSeriesExamPlacementRenderer as TimeSeriesExamPlacementRenderer,
    TimeSeriesExamPromptRenderer as TimeSeriesExamPromptRenderer,
)
