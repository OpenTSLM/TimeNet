"""A base for connectors that turn one source of Caravan into river discharge forecasting tasks.

`Caravan <https://doi.org/10.1038/s41597-023-01975-w>`_ collects the daily discharge of river gauges from several
published datasets, here called sources. The CSV release is one large archive without random access. It holds a table
with the gauges of each source, and then one file per gauge with weather, soil and discharge columns. The files of a
source follow each other.
"""

from abc import ABC
from collections.abc import Iterator
import csv
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
import io
from pathlib import Path, PurePosixPath
import tarfile
from typing import Any, ClassVar

import numpy as np
import pyarrow as pa
import pyarrow.csv as pa_csv

from timenet.connectors import BaseConnector
from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet.types.clock import US_PER_S
from timenet_connectors.download import Artifact, download_files
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset


ARCHIVE_URL = "https://zenodo.org/records/15530022/files/Caravan-csv.tar.gz"
"""The CSV release of Caravan 1.6."""
ARCHIVE_SHA256 = "af89d7f43c0e5ce971991562af6cf4dbfb07f7014295ffb4dafd6c575b847ba1"

_STREAMFLOW = ForecastVariable(
    name="streamflow",
    spec=TimeSeriesSpec(
        spec_type="caravan_daily_streamflow",
        name="Daily streamflow",
        unit_value=ureg.millimeter / ureg.day,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED, description="The source has no discharge for the gauge on this day."
        ),
    ),
    description="the daily mean discharge of a river at one gauge, divided by the area of its catchment",
)
_DAY = RegularAxis(period_us=Fraction(86_400 * US_PER_S))


@dataclass(frozen=True)
class CaravanGauge:
    """A row of the gauge table of a source."""

    gauge_id: str
    """The source and the station number, such as ``camels_01013500``."""
    name: str
    country: str
    latitude: float
    longitude: float

    @property
    def station(self) -> str:
        """The number of the station at the agency that runs it."""
        return self.gauge_id.partition("_")[2]


class BaseCaravanForecastConnector(BaseConnector[Path], ABC):
    """Base class for connectors of one Caravan source.

    Subclasses pass ``source``, the folder of the source in the archive, as a class keyword::

        class CamelsUsForecastConnector(BaseCaravanForecastConnector, source="camels"):
            pass
    """

    SOURCE: ClassVar[str]
    """The folder of the source in the archive."""
    LAST_DAY: ClassVar[date | None] = None
    """The last day to store, if the source has incomplete days after it."""

    def __init_subclass__(cls, *, source: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        cls.SOURCE = source

    async def download_async(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """Download the archive once for the connectors of all sources.

        The archive goes beside the folder of the dataset. The build removes only that folder, so the next Caravan
        connector finds the archive there.

        Args:
            cache_dir: The download folder of the dataset.

        Returns:
            The archive.
        """
        [archive] = await download_files(
            [Artifact(ARCHIVE_URL, cache_dir.parent / "caravan-csv-1.6.tar.gz", sha256=ARCHIVE_SHA256)]
        )
        return archive

    def convert(self, archive: Path) -> TimeFDataset:
        """Build one Record per gauge and forecasting tasks for its discharge.

        Args:
            archive: The Caravan archive.

        Returns:
            The dataset.
        """
        return build_forecasting_dataset(self.metadata(), self.SOURCE, self.series(archive))

    def series(self, archive: Path) -> Iterator[ForecastSeries]:
        """Read the discharge of each gauge from its first to its last observed day.

        Args:
            archive: The Caravan archive.

        Yields:
            Each gauge whose discharge changes.

        Raises:
            TimeNetConnectorError: If the files of the source do not match its gauge table.
        """
        gauges: dict[str, CaravanGauge] = {}
        found: set[str] = set()
        with tarfile.open(archive, "r|gz") as tar:
            for member in tar:
                path = PurePosixPath(member.name)
                if path.name == f"attributes_other_{self.SOURCE}.csv":
                    gauges = {gauge.gauge_id: gauge for gauge in _read_gauges(_content(tar, member))}
                elif path.match(f"timeseries/csv/{self.SOURCE}/*.csv"):
                    if path.stem not in gauges:
                        raise TimeNetConnectorError(f"{path} has no row in the gauge table")
                    found.add(path.stem)
                    yield from _series(gauges[path.stem], _content(tar, member), self.LAST_DAY)
                elif found:
                    # The files of the other sources follow. Reading them would take minutes.
                    break
        missing = gauges.keys() - found
        if missing or not found:
            raise TimeNetConnectorError(
                f"{self.SOURCE}: found {len(found)} gauge files, and none for {sorted(missing)}"
            )


def _content(tar: tarfile.TarFile, member: tarfile.TarInfo) -> bytes:
    file = tar.extractfile(member)
    if file is None:
        raise TimeNetConnectorError(f"{member.name} is not a file")
    return file.read()


def _read_gauges(content: bytes) -> Iterator[CaravanGauge]:
    for row in csv.DictReader(io.StringIO(content.decode())):
        yield CaravanGauge(
            gauge_id=row["gauge_id"],
            name=row["gauge_name"],
            country=row["country"],
            latitude=float(row["gauge_lat"]),
            longitude=float(row["gauge_lon"]),
        )


def _series(gauge: CaravanGauge, content: bytes, last_day: date | None) -> Iterator[ForecastSeries]:
    """Yield the series of a gauge up to a last day, or nothing if it has no two different values.

    The source rounds to 0.01 mm/day, so a gauge in a very dry catchment can be zero on every day.

    Raises:
        TimeNetConnectorError: If the days are not consecutive, or a discharge is negative.
    """
    options = pa_csv.ConvertOptions(
        include_columns=["date", "streamflow"], column_types={"date": pa.date32(), "streamflow": pa.float32()}
    )
    table = pa_csv.read_csv(io.BytesIO(content), convert_options=options)
    days = table["date"].to_numpy()
    values = table["streamflow"].to_numpy()
    if (np.diff(days) != np.timedelta64(1, "D")).any():
        raise TimeNetConnectorError(f"{gauge.gauge_id}: the days are not consecutive")
    if (values < 0).any():
        raise TimeNetConnectorError(f"{gauge.gauge_id}: found a negative discharge")
    if last_day is not None:
        values = values[days <= np.datetime64(last_day)]
    observed = np.flatnonzero(~np.isnan(values))
    if len(observed) == 0 or (values[observed] == values[observed[0]]).all():
        return
    first, last = observed[0], observed[-1]
    yield ForecastSeries(
        item_id=gauge.gauge_id,
        axis=_DAY,
        targets=((_STREAMFLOW, pa.array(values[first : last + 1])),),
        metadata={
            "start": str(days[first]),
            "station": gauge.station,
            "gauge_name": gauge.name,
            "country": gauge.country,
            "latitude": gauge.latitude,
            "longitude": gauge.longitude,
        },
    )
