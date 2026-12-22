"""TSQA forecasts as numeric prediction tasks or free-text answers."""

from dataclasses import dataclass
import re
from typing import Self

from timenet.dataset import TimeFDataset
from timenet.types import ForecastingTask
from timenet_connectors.datasets.time_mqa.tsqa.free_answer import FreeAnswerRow
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow, TaskRow


_HORIZON = re.compile(r"Please predict the next (?P<horizon>\d+) time series point given information above\.$")
_PREDICTIONS = re.compile(r"Based on the given information, the predictions are \[[^\[\]]*\]\.")


def parse_forecasting_row(row: ReleaseRow) -> TaskRow:
    """Rows asking for the next values are parsed as numeric forecasts. Other forecasts are parsed as free text.

    Returns:
        The task row selected by the question format.
    """
    if _HORIZON.search(row.question):
        return SeriesForecastingRow.from_release_row(row)
    return FreeAnswerRow.from_release_row(row)


@dataclass(frozen=True)
class SeriesForecastingRow:
    """Historical readings and the expected future values from one forecasting row."""

    row: ReleaseRow
    history: PrintedSeries
    future: PrintedSeries

    @classmethod
    def from_release_row(cls, row: ReleaseRow) -> Self:
        """History and future values are read from the question and answer.

        Returns:
            The parsed series forecast.

        Raises:
            TimeNetConnectorError: If a series is invalid or the prediction count differs from the requested horizon.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through the ReleaseRow methods
        history = row.only_printed_series_of_question()
        row.match_of_answer_template(_PREDICTIONS)
        future = row.only_printed_series_of_answer()
        horizon = _horizon_of_question(row)
        if len(future.values) != horizon:
            raise row.malformed(f"the question asks for {horizon} values, but the answer prints {len(future.values)}")
        return cls(row=row, history=history, future=future)

    def add_records_and_task_to(self, dataset: TimeFDataset) -> ForecastingTask:
        """History and future values are stored separately and linked by a forecasting task."""
        history = dataset.add_record(
            self.history.create_record(self.row.record_metadata("history"), time_axis=self.row.time_axis)
        )
        future = dataset.add_record(
            self.future.create_record(self.row.record_metadata("future"), time_axis=self.row.time_axis)
        )
        task = ForecastingTask(
            inputs=[history],
            targets=[future],
            prompt=self.row.question_with_series_placeholders((self.history,)),
            metadata=self.row.task_metadata(),
        )
        dataset.add_task(task)
        return task


def _horizon_of_question(row: ReleaseRow) -> int:
    """The forecast length is read from the question.

    Returns:
        The requested number of future samples.

    Raises:
        TimeNetConnectorError: If the question does not specify a forecast length.
    """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
    match = _HORIZON.search(row.question)
    if match is None:
        raise row.malformed("the question does not ask for the next values of the series")
    return int(match["horizon"])
