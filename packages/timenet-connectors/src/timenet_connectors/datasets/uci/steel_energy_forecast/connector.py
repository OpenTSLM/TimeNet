"""Forecasting tasks from the electricity use of a steel company."""

from datetime import datetime, time, timedelta
from fractions import Fraction
from pathlib import Path

import pyarrow as pa
from pydantic import ConfigDict, Field
from typing_extensions import override

from timenet.connectors import BaseConnector
from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.download import ensure_archive
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset
from timenet_connectors.sources.readers import CsvDataReader, DataRow


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip"
_ARCHIVE_SHA256 = "d82d28b33780ff1582507fcf08ae764ff648af459d58234370c551e62aadeaef"
_STEP = timedelta(minutes=15)

_USAGE = ForecastVariable(
    name="electricity_usage",
    spec=TimeSeriesSpec(
        spec_type="steel_plant_electricity_usage",
        name="Electricity use per 15 minutes",
        unit_value=ureg.kilowatt_hour,
    ),
    description="the electricity that a steel company in South Korea uses in each 15 minutes",
)


class _Row(DataRow):
    """The columns that the connector reads. The file starts with a byte order mark, which ends up in the first name."""

    model_config = ConfigDict(extra="ignore")

    date: str = Field(alias="\ufeffdate")
    usage_kwh: float = Field(alias="Usage_kWh")


class SteelEnergyForecastConnector(BaseConnector[Path]):
    """Convert the electricity use series of Sathishkumar et al. (2021)."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "Steel_industry_data.csv"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record with the whole series, and its forecasting tasks.

        Args:
            path: The path of the table.

        Returns:
            The dataset.

        Raises:
            TimeNetConnectorError: If the rows are not exactly 15 minutes apart.
        """
        rows = list(CsvDataReader(path, _Row).iter_rows())
        times = [_end_of_step(row.date) for row in rows]
        if any(end != times[0] + step * _STEP for step, end in enumerate(times)):
            raise TimeNetConnectorError(f"{path.name}: expected one row every 15 minutes")
        series = ForecastSeries(
            item_id="steel_plant",
            axis=RegularAxis(period_us=Fraction(_STEP // timedelta(microseconds=1))),
            targets=((_USAGE, pa.array([row.usage_kwh for row in rows], pa.float32())),),
            metadata={"start": (times[0] - _STEP).isoformat()},
        )
        return build_forecasting_dataset(self.metadata(), "electricity meter", iter([series]))


def _end_of_step(label: str) -> datetime:
    """Return the end of the 15 minutes that a row covers.

    The source labels the last row of each day with 00:00 and the date of that day, instead of the next one.
    """
    end = datetime.strptime(label, "%d/%m/%Y %H:%M")
    return end + timedelta(days=1) if end.time() == time.min else end


CONNECTOR = SteelEnergyForecastConnector
