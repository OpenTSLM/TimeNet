"""Forecasting tasks from the hourly number of rented public bikes in Seoul."""

from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path

import pyarrow as pa
import pyarrow.csv as pacsv
from typing_extensions import override

from timenet.connectors import BaseConnector
from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.download import ensure_archive
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip"
_ARCHIVE_SHA256 = "139e9908f0a3544bb222386855c9ce107e96467306bb8e4ce936aab59e7baac4"
_HOUR = timedelta(hours=1)

_RENTALS = ForecastVariable(
    name="rented_bikes",
    spec=TimeSeriesSpec(
        spec_type="bike_rental_count",
        name="Rented bikes",
        unit_value=ureg.dimensionless,
        dtype="int32",
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The source marks these hours as not functioning and gives no real count for them.",
        ),
    ),
    description="the number of public bikes rented per hour in Seoul",
)


class SeoulBikeForecastConnector(BaseConnector[Path]):
    """Convert the hourly bike rentals. Hours that the source marks as not functioning become missing."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "SeoulBikeData.csv"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record with the rentals of a year.

        Args:
            path: The path of the table.

        Returns:
            The dataset.

        Raises:
            TimeNetConnectorError: If the rows are not exactly one hour apart, or an hour that is marked as not
                functioning has a count.
        """
        # The degree sign in the header of a column is not UTF-8.
        table = pacsv.read_csv(path, read_options=pacsv.ReadOptions(encoding="cp1252"))
        dates, hours = table["Date"].to_pylist(), table["Hour"].to_pylist()
        times = [datetime.strptime(date, "%d/%m/%Y") + hour * _HOUR for date, hour in zip(dates, hours, strict=True)]
        if any(time != times[0] + step * _HOUR for step, time in enumerate(times)):
            raise TimeNetConnectorError(f"{path.name}: expected one row every hour")
        counts: list[int | None] = []
        for time, count, functioning in zip(
            times, table["Rented Bike Count"].to_pylist(), table["Functioning Day"].to_pylist(), strict=True
        ):
            if functioning == "No" and count != 0:
                raise TimeNetConnectorError(f"{path.name}, {time}: expected no rentals in an hour without service")
            counts.append(None if functioning == "No" else count)
        series = ForecastSeries(
            item_id="seoul",
            axis=RegularAxis(period_us=Fraction(_HOUR // timedelta(microseconds=1))),
            targets=[(_RENTALS, pa.array(counts, pa.int32()))],
            metadata={"start": times[0].isoformat(), "time_zone": "Asia/Seoul"},
        )
        return build_forecasting_dataset(self.metadata(), "public bike system", iter([series]))


CONNECTOR = SeoulBikeForecastConnector
