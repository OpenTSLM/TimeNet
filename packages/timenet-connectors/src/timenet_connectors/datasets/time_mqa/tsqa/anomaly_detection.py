"""Classification tasks for TSQA anomaly labels."""

from dataclasses import dataclass
import re
from typing import Self

from timenet.dataset import TimeFDataset
from timenet.types import Annotation, ClassificationTask, Label, LabelSet
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow


# The labels are the words of the released answers.
ANOMALY_POINT = LabelSet(
    [
        Label(name="Normal Point", description="The series includes no anomaly."),
        Label(name="Anomaly Point", description="The series includes an anomaly."),
    ],
    annotations=[Annotation("name", value="anomaly_point")],
)
_ANSWER = re.compile(r"Based on the given information, this time series includes (?P<label>.+)\.")


@dataclass(frozen=True)
class AnomalyDetectionRow:
    """One printed series paired with its anomaly label."""

    row: ReleaseRow
    series: PrintedSeries
    label: str

    @classmethod
    def from_release_row(cls, row: ReleaseRow) -> Self:
        """The series and released label are read from the row.

        Returns:
            The parsed anomaly row.

        Raises:
            TimeNetConnectorError: If the question does not contain one series or the label is not allowed.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by the ReleaseRow methods
        return cls(
            row=row,
            series=row.only_printed_series_of_question(),
            label=row.label_of_answer(_ANSWER, ANOMALY_POINT),
        )

    def add_records_and_task_to(self, dataset: TimeFDataset) -> ClassificationTask:
        """The printed series is stored and linked to its classification task."""
        record = dataset.add_record(
            self.series.create_record(self.row.record_metadata("series_1"), time_axis=self.row.time_axis)
        )
        task = ClassificationTask(
            inputs=[record],
            prompt=self.row.question_with_series_placeholders((self.series,)),
            targets=self.label,
            label_set=ANOMALY_POINT,
            metadata=self.row.task_metadata(),
        )
        dataset.add_task(task)
        return task
