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


_RETURNS = re.compile(
    r"two weeks prior to the earnings call was (\[[^\[\]]+\])\.\n"
    r"Your goal is to predict whether .+ will increase or decrease the day after the earnings call\.$"
)
_TEXT_FORECAST = re.compile(
    r"Please analyze the data and provide a target (?:price|result|Travel Volume result) on "
    r".+ with a summary of the findings\.$"
)


def parse_forecasting_row(row: ReleaseRow) -> TaskRow:
    """The forecast type is determined from the instruction at the end of the question.

    Returns:
        The task row selected by the question format.

    Raises:
        TimeNetConnectorError: If the forecast template or the historical returns are invalid.
    """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
    if horizon := _HORIZON.search(row.question):
        return SeriesForecastingRow.from_release_row(row, int(horizon["horizon"]))
    if _TEXT_FORECAST.search(row.question):
        # Citations in the prose are kept as text.
        return FreeAnswerRow(row, ())
    if returns := _RETURNS.search(row.question):
        series = row.printed_series(returns[1])
        if len(series) != 1:
            raise row.malformed("invalid historical returns before the earnings call")
        history = PrintedSeries(returns.start(1), returns.end(1), series[0].values)
        return FreeAnswerRow(row, (history,))
    raise row.malformed("unknown forecast instruction")


@dataclass(frozen=True)
class SeriesForecastingRow:
    """Historical readings and the expected future values from one forecasting row."""

    row: ReleaseRow
    history: PrintedSeries
    future: PrintedSeries

    @classmethod
    def from_release_row(cls, row: ReleaseRow, horizon: int) -> Self:
        """History and future values are read from the question and answer.

        Returns:
            The parsed series forecast.

        Raises:
            TimeNetConnectorError: If a series is invalid or the prediction count differs from the requested horizon.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through the ReleaseRow methods
        history = row.only_printed_series_of_question()
        row.match_of_answer_template(_PREDICTIONS)
        future = row.only_printed_series_of_answer()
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
