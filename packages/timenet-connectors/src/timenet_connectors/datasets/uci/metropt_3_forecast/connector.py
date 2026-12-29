"""Forecasting tasks from the motor current of an air compressor on a metro train."""

from collections.abc import Iterator
from fractions import Fraction
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.csv as pacsv
from typing_extensions import override

from timenet.connectors import BaseConnector
from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import TimeSeriesSpec, ureg
from timenet.types.clock import US_PER_S
from timenet_connectors.download import ensure_archive
from timenet_connectors.sources.forecasting import (
    FUTURE_STEPS,
    MIN_OBSERVED_HISTORY,
    ForecastSeries,
    ForecastVariable,
    build_forecasting_dataset,
)


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/791/metropt+3+dataset.zip"
_ARCHIVE_SHA256 = "aab991a970e58210de853bb8078ce0e63abb4d9412fdc5c79792dae3d8e1721a"
# The authors write: "The first month can be used for training the model, and the rest is for testing."
# https://archive.ics.uci.edu/dataset/791/metropt+3+dataset
_TEST_START = np.datetime64("2020-03-01T00:00:00", "s")
_LONGEST_STEP_S = 15
"""Readings are 9 to 13 seconds apart. A longer step is a gap in the recording and starts a new series."""

_CURRENT = ForecastVariable(
    name="motor_current",
    spec=TimeSeriesSpec(
        spec_type="compressor_motor_current",
        name="Compressor motor current",
        unit_value=ureg.ampere,
    ),
    description=(
        "the current in one phase of the motor of an air compressor on a metro train, read about every 10 seconds"
    ),
)


class MetroPT3ForecastConnector(BaseConnector[Path]):
    """Convert the motor current of the training month, with one series per recording without gaps."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "MetroPT3(AirCompressor).csv"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record for each recording that is long enough for a task.

        Args:
            path: The path of the table.

        Returns:
            The dataset.
        """
        columns = pacsv.ConvertOptions(include_columns=["timestamp", "Motor_current"])
        table = pacsv.read_csv(path, convert_options=columns)
        times = table["timestamp"].to_numpy().astype("datetime64[s]")
        training = times < _TEST_START
        series = _series(times[training], table["Motor_current"].to_numpy()[training])
        return build_forecasting_dataset(self.metadata(), "air compressor", series)


def _series(times: np.ndarray, current: np.ndarray) -> Iterator[ForecastSeries]:
    """Yield a series for each recording without gaps.

    The times are whole seconds, and the real step is a little shorter than 10 seconds. Each series therefore gets
    its mean step as the period of its axis.

    Raises:
        TimeNetConnectorError: If a reading is further than one step from its time on the axis.
    """
    starts = np.flatnonzero(np.diff(times.astype(np.int64)) > _LONGEST_STEP_S) + 1
    for run_times, run_current in zip(np.split(times, starts), np.split(current, starts), strict=True):
        if len(run_times) < MIN_OBSERVED_HISTORY + FUTURE_STEPS:
            continue
        start = str(run_times[0])
        elapsed_us = (run_times - run_times[0]).astype(np.int64) * US_PER_S
        period_us = round(int(elapsed_us[-1]) / (len(elapsed_us) - 1))
        if np.abs(elapsed_us - np.arange(len(elapsed_us)) * period_us).max() > period_us:
            raise TimeNetConnectorError(f"the recording from {start} has no regular clock")
        yield ForecastSeries(
            item_id=start,
            axis=RegularAxis(period_us=Fraction(period_us)),
            targets=[(_CURRENT, pa.array(run_current, pa.float32()))],
            metadata={"start": start},
        )


CONNECTOR = MetroPT3ForecastConnector
