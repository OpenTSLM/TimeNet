"""Forecasting tasks from the hourly westbound traffic on Interstate 94 in Minnesota."""

from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from zoneinfo import ZoneInfo

import pyarrow as pa
import pyarrow.csv as pacsv
from typing_extensions import override

from timenet.connectors import BaseConnector
from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.download import ensure_archive
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/492/metro+interstate+traffic+volume.zip"
_ARCHIVE_SHA256 = "b99aeabcbd6cc86f642da3a79d90883425798f58abd3b3302da2fa19dda73768"
_TIME_ZONE = "America/Chicago"
_HOUR = timedelta(hours=1)
_LONGEST_GAP = timedelta(days=30)
"""A longer gap starts a new series. The source has one, from August 2014 to June 2015."""

_TRAFFIC = ForecastVariable(
    name="traffic_volume",
    spec=TimeSeriesSpec(
        spec_type="hourly_traffic_volume",
        name="Traffic volume",
        unit_value=ureg.dimensionless,
        dtype="int32",
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The source has no row for the hour, or its local time occurs twice when summer time ends.",
        ),
    ),
    description="the number of vehicles per hour on westbound Interstate 94 between Minneapolis and St Paul",
)


class MetroInterstateForecastConnector(BaseConnector[Path]):
    """Convert the hourly traffic volume to a clock without repeated hours, with missing hours as null."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the archive.

        Args:
            cache_dir: The folder for the archive and its contents.

        Returns:
            The path of the table.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        return folder / "Metro_Interstate_Traffic_Volume.csv.gz"

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record for each side of the long gap in the source.

        Args:
            path: The path of the table.

        Returns:
            The dataset.
        """
        return build_forecasting_dataset(self.metadata(), "traffic counter", _series(_read_counts(path)))


def _read_counts(path: Path) -> dict[datetime, int]:
    """Return the traffic volume by the UTC start of the hour.

    The source repeats an hour for each weather description. It gives local times, so the hour that
    occurs twice when summer time ends has one row for two hours. That hour is left out.

    Raises:
        TimeNetConnectorError: If the rows of an hour disagree about the traffic volume.
    """
    table = pacsv.read_csv(path)
    counts: dict[datetime, int] = {}
    for local, count in zip(table["date_time"].to_pylist(), table["traffic_volume"].to_pylist(), strict=True):
        time = local.replace(tzinfo=ZoneInfo(_TIME_ZONE))
        if time.utcoffset() != time.replace(fold=1).utcoffset():
            continue
        if counts.setdefault(time.astimezone(UTC), count) != count:
            raise TimeNetConnectorError(f"{path.name}, {local}: found two different traffic volumes")
    return counts


def _series(counts: dict[datetime, int]) -> Iterator[ForecastSeries]:
    """Yield an hourly series for each part of the recording between two long gaps."""
    times = sorted(counts)
    after_gap = [later for earlier, later in pairwise(times) if later - earlier > _LONGEST_GAP]
    before_gap = [earlier for earlier, later in pairwise(times) if later - earlier > _LONGEST_GAP]
    for start, end in zip([times[0], *after_gap], [*before_gap, times[-1]], strict=True):
        values = [counts.get(start + step * _HOUR) for step in range((end - start) // _HOUR + 1)]
        local_start = start.astimezone(ZoneInfo(_TIME_ZONE)).isoformat()
        yield ForecastSeries(
            item_id=local_start,
            axis=RegularAxis(period_us=Fraction(_HOUR // timedelta(microseconds=1))),
            targets=[(_TRAFFIC, pa.array(values, pa.int32()))],
            metadata={"start": local_start, "time_zone": _TIME_ZONE, "station": "MnDOT ATR 301"},
        )


CONNECTOR = MetroInterstateForecastConnector
