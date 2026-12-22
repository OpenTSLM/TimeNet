"""Answer tasks built from released text answers and any series in their questions."""

from dataclasses import dataclass

from timenet.dataset import TimeFDataset
from timenet.dataset.axis import OrdinalAxis
from timenet.types import AnswerTask
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow


@dataclass(frozen=True)
class FreeAnswerRow:
    """A free-text answer paired with the series parsed from its question."""

    row: ReleaseRow
    series: tuple[PrintedSeries, ...]

    def add_records_and_task_to(self, dataset: TimeFDataset) -> AnswerTask:
        """The question series are stored as inputs to a text answer task."""
        records = [
            dataset.add_record(
                printed.create_record(self.row.record_metadata(f"series_{number}"), time_axis=OrdinalAxis())
            )
            for number, printed in enumerate(self.series, start=1)
        ]
        task = AnswerTask(
            inputs=records,
            prompt=self.row.question_with_series_placeholders(self.series),
            targets=self.row.answer,
            metadata=self.row.task_metadata(),
        )
        dataset.add_task(task)
        return task
