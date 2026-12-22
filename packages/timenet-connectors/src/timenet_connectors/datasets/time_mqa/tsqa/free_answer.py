"""Answer tasks built from released text answers and any series in their questions."""

from dataclasses import dataclass
from typing import Self

from timenet.dataset import TimeFDataset
from timenet.types import AnswerTask
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow, find_printed_series


@dataclass(frozen=True)
class FreeAnswerRow:
    """A free-text answer paired with the series parsed from its question."""

    row: ReleaseRow
    series: tuple[PrintedSeries, ...]

    @classmethod
    def from_release_row(cls, row: ReleaseRow) -> Self:
        """The displayed series are parsed and the answer text is kept as released."""
        return cls(row=row, series=find_printed_series(row.question))

    def add_records_and_task_to(self, dataset: TimeFDataset) -> AnswerTask:
        """The question series are stored as inputs to a text answer task."""
        records = [
            dataset.add_record(
                printed.create_record(self.row.record_metadata(f"series_{number}"), time_axis=self.row.time_axis)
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
