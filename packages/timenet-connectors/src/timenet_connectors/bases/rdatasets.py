"""A base for connectors that turn one table of the Rdatasets collection into forecasting tasks.

`Rdatasets <https://vincentarelbundock.github.io/Rdatasets/>`_ holds the example data of many R packages as CSV
files. The tables that this base reads have one row per time step. Key columns, such as a state and an industry, name
the series of a row, and the rows of a series are in time order.
"""

from abc import ABC
from collections.abc import Callable, Iterator, Mapping, Sequence
import csv
from dataclasses import dataclass
from datetime import date, datetime
from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from typing import Any, ClassVar

import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import OrdinalAxis, RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types.clock import US_PER_S
from timenet_connectors.download import Artifact, download_files
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset


COMMIT = "1dcc2bf5f955cc1224a3e1307256e1fe86b68dae"
"""The commit of the Rdatasets repository that all connectors read."""

Row = Mapping[str, str]
"""The cells of one CSV row by column name."""


@dataclass(frozen=True)
class Cadence:
    """The time step of a table."""

    name: str
    axis: RegularAxis | OrdinalAxis
    step_number: Callable[[str], int]
    """Turns a time label into a number that grows by one per step."""


def _month(label: str) -> int:
    month = datetime.strptime(label, "%Y %b")
    return month.year * 12 + month.month


def _week(label: str) -> int:
    year, week = label.split(" W")
    return date.fromisocalendar(int(year), int(week), 1).toordinal() // 7


def _five_minutes(label: str) -> int:
    return int(datetime.fromisoformat(label).timestamp()) // 300


# Months have no fixed length, so their steps only have an order.
MONTHLY = Cadence("month", OrdinalAxis(), _month)
WEEKLY = Cadence("week", RegularAxis(period_us=Fraction(7 * 86_400 * US_PER_S)), _week)
FIVE_MINUTES = Cadence("5 minutes", RegularAxis(period_us=Fraction(300 * US_PER_S)), _five_minutes)


class BaseRdatasetsForecastConnector(BaseConnector[Path], ABC):
    """Base class for connectors of one Rdatasets table.

    Subclasses pass ``table`` and ``sha256`` as class keywords and describe the columns. If some rows or series must
    not be in the dataset, they override :meth:`select`::

        class AusBirthsForecastConnector(BaseRdatasetsForecastConnector, table="fpp3/aus_births", sha256="71e0..."):
            KEYS = ("State",)
            TIME = "Month"
            CADENCE = MONTHLY
            VALUE = "Births"
            TARGET = ForecastVariable("births", SPEC, "the monthly number of births in one Australian state")
    """

    TABLE: ClassVar[str]
    """The R package and the name of the table."""
    SHA256: ClassVar[str]
    KEYS: ClassVar[Sequence[str]] = ()
    """The columns that together name a series. Empty if the table is one series."""
    TIME: ClassVar[str]
    """The column with the time label."""
    CADENCE: ClassVar[Cadence]
    VALUE: ClassVar[str]
    """The column to forecast."""
    TARGET: ClassVar[ForecastVariable]
    HELD_OUT_FROM: ClassVar[str | None] = None
    """The label of the first step that is not stored, because a published evaluation predicts it."""

    def __init_subclass__(cls, *, table: str, sha256: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        cls.TABLE = table
        cls.SHA256 = sha256

    async def download_async(self, cache_dir: Path) -> Path:
        """Download the table.

        Args:
            cache_dir: The folder for the file.

        Returns:
            The path of the CSV file.
        """
        url = f"https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/{COMMIT}/csv/{self.TABLE}.csv"
        path = cache_dir / Path(url).name
        await download_files([Artifact(url, path, sha256=self.SHA256)])
        return path

    def convert(self, path: Path) -> TimeFDataset:
        """Build one Record per series, and its forecasting tasks.

        Args:
            path: The path of the CSV file.

        Returns:
            The dataset.
        """
        return build_forecasting_dataset(self.metadata(), self.TABLE, self._series(path))

    def key(self, row: Row) -> tuple[str, ...]:
        """Return the cells that name the series of a row: those of :attr:`KEYS` by default.

        Args:
            row: A row of the table.

        Returns:
            The name of the series, in parts.
        """
        return tuple(row[column] for column in self.KEYS)

    def select(self, rows: Sequence[Row]) -> Sequence[Row]:  # ruff: ignore[no-self-use] - subclasses use self
        """Return the rows of a series to convert: all by default, or none to leave the series out.

        Args:
            rows: The rows of one series, in time order.

        Returns:
            The rows to convert.
        """
        return rows

    def value(self, row: Row) -> float | None:
        """Return the number to store for a row: that of :attr:`VALUE` by default.

        Args:
            row: A row of the table.

        Returns:
            The number, or None if the source has none.
        """
        return float(row[self.VALUE])

    def details(self, rows: Sequence[Row]) -> dict[str, str]:
        """Return the metadata that identifies a series: the cells of :attr:`KEYS` by default.

        Args:
            rows: The rows of one series.

        Returns:
            The metadata for the Record.
        """
        return {column.lower().replace(" ", "_"): rows[0][column] for column in self.KEYS}

    def _series(self, path: Path) -> Iterator[ForecastSeries]:
        groups: dict[tuple[str, ...], list[Row]] = {}
        with path.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                groups.setdefault(self.key(row), []).append(row)
        for key, group in groups.items():
            rows = self._before_held_out(self.select(group))
            if rows:
                yield ForecastSeries(
                    item_id=" / ".join(key) or self.TABLE,
                    axis=self.CADENCE.axis,
                    targets=((self.TARGET, self._values(rows)),),
                    metadata={"start": rows[0][self.TIME], "frequency": self.CADENCE.name, **self.details(rows)},
                )

    def _before_held_out(self, rows: Sequence[Row]) -> Sequence[Row]:
        if self.HELD_OUT_FROM is None:
            return rows
        end = self.CADENCE.step_number(self.HELD_OUT_FROM)
        return [row for row in rows if self.CADENCE.step_number(row[self.TIME]) < end]

    def _values(self, rows: Sequence[Row]) -> pa.Array:
        """Return one value per step, with null for each step that has no row.

        Raises:
            TimeNetConnectorError: If the rows are not in time order, or two rows have the same step.
        """
        steps = [self.CADENCE.step_number(row[self.TIME]) for row in rows]
        if any(later <= earlier for earlier, later in pairwise(steps)):
            raise TimeNetConnectorError(f"{self.TABLE} {self.key(rows[0])}: a time step is repeated or out of order")
        values: list[float | None] = [None] * (steps[-1] - steps[0] + 1)
        for step, row in zip(steps, rows, strict=True):
            values[step - steps[0]] = self.value(row)
        return pa.array(values, pa.float32())
