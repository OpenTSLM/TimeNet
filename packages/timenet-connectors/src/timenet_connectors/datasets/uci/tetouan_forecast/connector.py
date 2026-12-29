"""Forecasting tasks from the electric power that three zones of Tetouan use."""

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


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/849/power+consumption+of+tetouan+city.zip"
_ARCHIVE_SHA256 = "3c4bf684161180937043a9fb65701a83d44b740b0d42f0492b6e7aec57ddbbfe"
_STEP = timedelta(minutes=10)

_POWER = TimeSeriesSpec(
    spec_type="distribution_zone_power",
    name="Power consumption of a distribution network",
    unit_value=ureg.kilowatt,
)


class _Row(DataRow):
    """The columns that the connector reads. The names of zones 2 and 3 have two spaces in the source."""

    model_config = ConfigDict(extra="ignore")

    time: str = Field(alias="DateTime")
    zone_1: float = Field(alias="Zone 1 Power Consumption")
    zone_2: float = Field(alias="Zone 2  Power Consumption")
    zone_3: float = Field(alias="Zone 3  Power Consumption")


class TetouanForecastConnector(BaseConnector[Path]):
    """Convert the power consumption series of Salam and El Hibaoui (2018)."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "Tetuan City power consumption.csv"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record with the three zones, and forecasting tasks for each zone.

        Args:
            path: The path of the table.

        Returns:
            The dataset.

        Raises:
            TimeNetConnectorError: If the rows are not exactly 10 minutes apart.
        """
        rows = list(CsvDataReader(path, _Row).iter_rows())
        times = [datetime.strptime(row.time, "%m/%d/%Y %H:%M") for row in rows]
        if any(time != times[0] + step * _STEP for step, time in enumerate(times)):
            raise TimeNetConnectorError(f"{path.name}: expected one row every 10 minutes")
        zones = {
            1: [row.zone_1 for row in rows],
            2: [row.zone_2 for row in rows],
            3: [row.zone_3 for row in rows],
        }
        series = ForecastSeries(
            item_id="tetouan",
            axis=RegularAxis(period_us=Fraction(_STEP // timedelta(microseconds=1))),
            targets=[(_zone(number), pa.array(values, pa.float32())) for number, values in zones.items()],
            metadata={"start": times[0].isoformat()},
        )
        return build_forecasting_dataset(self.metadata(), "distribution networks", iter([series]))


def _zone(number: int) -> ForecastVariable:
    return ForecastVariable(
        name=f"zone_{number}_power",
        spec=_POWER,
        description=f"the electric power used by zone {number} of the city of Tetouan in Morocco, every 10 minutes",
    )


CONNECTOR = TetouanForecastConnector
