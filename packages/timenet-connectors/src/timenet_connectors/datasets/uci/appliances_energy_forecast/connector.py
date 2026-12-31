"""Forecasting tasks from the energy use of the appliances in one house."""

from datetime import datetime, timedelta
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


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip"
_ARCHIVE_SHA256 = "2fccf354445d886e7917620b0195db1f3e3e34d5a067a93b844694a4c561255a"
_STEP = timedelta(minutes=10)

_APPLIANCES = ForecastVariable(
    name="appliances_energy",
    spec=TimeSeriesSpec(
        spec_type="household_appliances_energy",
        name="Energy use of the appliances per 10 minutes",
        unit_value=ureg.watt_hour,
    ),
    description="the energy that the appliances of one house in Belgium use in each 10 minutes",
)


class _Row(DataRow):
    """The columns that the connector reads."""

    model_config = ConfigDict(extra="ignore")

    date: datetime
    appliances: int = Field(alias="Appliances")


class AppliancesEnergyForecastConnector(BaseConnector[Path]):
    """Convert the appliances energy series of Candanedo et al. (2017)."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "energydata_complete.csv"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record with the whole series, and its forecasting tasks.

        Args:
            path: The path of the table.

        Returns:
            The dataset.

        Raises:
            TimeNetConnectorError: If the rows are not exactly 10 minutes apart.
        """
        rows = list(CsvDataReader(path, _Row).iter_rows())
        start = rows[0].date
        if any(row.date != start + step * _STEP for step, row in enumerate(rows)):
            raise TimeNetConnectorError(f"{path.name}: expected one row every 10 minutes")
        series = ForecastSeries(
            item_id="house",
            axis=RegularAxis(period_us=Fraction(_STEP // timedelta(microseconds=1))),
            targets=((_APPLIANCES, pa.array([row.appliances for row in rows], pa.float32())),),
            metadata={"start": start.isoformat()},
        )
        return build_forecasting_dataset(self.metadata(), "energy meters", iter([series]))


CONNECTOR = AppliancesEnergyForecastConnector
