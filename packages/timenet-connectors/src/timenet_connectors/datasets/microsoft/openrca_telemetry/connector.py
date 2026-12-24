"""Connector for the telemetry of the OpenRCA benchmark, with one recording per deployment and day."""

from collections.abc import Callable, Iterator, Mapping
import csv
from dataclasses import asdict, dataclass, field
from datetime import datetime
from enum import StrEnum
from functools import lru_cache, partial
import hashlib
from itertools import pairwise
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import ClassVar
from zoneinfo import ZoneInfo

import duckdb
import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import IrregularAxis
from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.types import (
    US_PER_S,
    InputModality,
    MissingReason,
    MissingValues,
    TimeInterval,
    TimeOrigin,
    TimeSeriesSpec,
)
from timenet.types.clock import unix_us
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector


_DIGESTS: dict[str, str] = json.loads(Path(__file__).with_name("checksums.json").read_text())
_DAY_US = 24 * 60 * 60 * US_PER_S
_US_PER_MS = 1_000
_EVENT_ROWS = 131_072
_NUMBERS = {
    "rr",
    "sr",
    "cnt",
    "mrt",
    "count",
    "avg_time",
    "num",
    "succee_num",
    "succee_rate",
    "duration",
    "elapsedTime",
}
_KEYS = ("cmdb_id", "kpi_name", "name", "bomc_id", "itemid", "tc", "service", "serviceName")
_Load = Callable[[str, int], pa.Table]


class Deployment(StrEnum):
    """Systems that are recorded in OpenRCA. Market has two separate installations."""

    BANK = "Bank"
    MARKET_1 = "Market/cloudbed-1"
    MARKET_2 = "Market/cloudbed-2"
    TELECOM = "Telecom"


@dataclass(frozen=True)
class RecordingDay:
    """The deployment and local date that identify one recording."""

    system: Deployment
    date: str
    zone: ClassVar[ZoneInfo] = ZoneInfo("Asia/Shanghai")
    timezone: str = field(init=False, default=zone.key)

    @classmethod
    def from_record(cls, record: Record) -> "RecordingDay":
        """Reads the deployment and date from the metadata of a record.

        Returns:
            The deployment and local recording day.

        Raises:
            TimeNetConnectorError: If the deployment, date or timezone is invalid.
        """
        try:
            system = Deployment(record.metadata["system"])
            date = record.metadata["date"]
            if not isinstance(date, str) or record.metadata.get("timezone") != cls.zone.key:
                raise TimeNetConnectorError(f"Invalid OpenRCA recording {record.id}: {record.metadata}")
            datetime.strptime(date, "%Y_%m_%d")
        except (KeyError, ValueError) as exc:
            raise TimeNetConnectorError(f"Invalid OpenRCA recording {record.id}: {record.metadata}") from exc
        return cls(system, date)

    @property
    def midnight_us(self) -> int:
        """The start of the local day in Unix microseconds."""
        return unix_us(datetime.strptime(self.date, "%Y_%m_%d").replace(tzinfo=self.zone))

    def timestamp_factor_to_us(self, kind: str) -> int:
        """Returns the number of microseconds in one timestamp unit of a source table."""
        # The last three Bank trace files were published in seconds.
        if self.system == Deployment.TELECOM:
            return _US_PER_MS
        if kind != "trace" or (
            self.system == Deployment.BANK and self.date in {"2021_03_23", "2021_03_24", "2021_03_25"}
        ):
            return US_PER_S
        return _US_PER_MS


@dataclass(frozen=True, slots=True)
class _Slice:
    file: str
    batch: int
    start: int
    count: int
    first: int
    last: int
    keys: dict[str, str]

    def source(self, load: _Load, origin: int, specs: Mapping[str, TimeSeriesSpec]) -> Source:
        axis = IrregularAxis(first_us=self.first - origin, last_us=self.last - origin)

        def column(name: str) -> pa.Array:
            return load(self.file, self.batch)[name].slice(self.start, self.count).combine_chunks()

        def offsets() -> pa.Array:
            return pc.call_function("subtract", [column("unix_us"), origin])

        name = ", ".join(f"{key}={value}" for key, value in self.keys.items()) or f"events {self.batch:05d}"
        return Source(
            name,
            metadata=dict(self.keys),
            signals=[
                Signal.from_loader(
                    name=field,
                    spec=spec,
                    time_axis=axis,
                    n_values=self.count,
                    loader=partial(column, field),
                    time_offsets_loader=offsets,
                )
                for field, spec in specs.items()
            ],
        )


@dataclass(frozen=True)
class _Table:
    name: str
    specs: dict[str, TimeSeriesSpec]
    slices: list[_Slice]
    timestamp_factor_to_us: int

    def source(self, load: _Load, origin: int) -> Source:
        return Source(
            self.name,
            sources=[part.source(load, origin, self.specs) for part in self.slices],
            metadata={"timestamp_factor_to_us": self.timestamp_factor_to_us},
        )


def _type(kind: str, column: str) -> pa.DataType:
    if column in {"timestamp", "startTime"}:
        return pa.int64()
    if column in _NUMBERS or (column == "value" and kind == "metric"):
        return pa.float64()
    if column == "success":
        return pa.bool_()
    return pa.string()


def _spec(table: str, name: str, dtype: pa.DataType) -> TimeSeriesSpec:
    return TimeSeriesSpec(
        spec_type=f"openrca_{Path(table).stem}_{name}".lower(),
        name=f"{table} {name}",
        unit_value=None,
        dtype="str" if pa.types.is_string(dtype) else "bool" if pa.types.is_boolean(dtype) else "float64",
        modality=InputModality.TEXT if pa.types.is_string(dtype) else InputModality.TIME_SERIES,
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED, description="The field is absent from the source row."
        ),
    )


def _slices(file: str, batch: int, rows: pa.Table, keys: list[str]) -> Iterator[_Slice]:
    if rows["unix_us"].null_count:
        raise TimeNetConnectorError(f"{file}: missing timestamp")
    times = rows["unix_us"].to_numpy()
    changed = np.zeros(len(rows), dtype=bool)
    for key in keys:
        values = rows[key]
        # Some Telecom service metrics have a name and item ID but an empty BOMC code.
        if key != "bomc_id" and pc.call_function("any", [pc.call_function("equal", [values, ""])]).as_py():
            raise TimeNetConnectorError(f"{file}: missing metric identifier {key}")
        changed[1:] |= pc.call_function("not_equal", [values.slice(1), values.slice(0, len(rows) - 1)]).to_numpy()
    starts = [0, *np.flatnonzero(changed).tolist(), len(rows)]
    for start, stop in pairwise(starts):
        labels = {key: rows[key][start].as_py() for key in keys}
        yield _Slice(file, batch, start, stop - start, int(times[start]), int(times[stop - 1]), labels)


def _stage(db: duckdb.DuckDBPyConnection, path: Path, member: str, day: RecordingDay, root: Path) -> _Table:
    """Sorts one source file into a temporary Parquet file.

    Metric files mix the samples of all components and metrics, and event files are not fully ordered by
    time. The rows are therefore sorted by metric and time, or by time alone for events. DuckDB is used
    because source files can be several gigabytes large. It sorts them in parts and moves data to disk when
    memory runs low. Each metric series and each batch of events is then one range of rows, which is read
    only when its values are needed.

    Returns:
        The table with the position of each metric series or event batch in the Parquet file.

    Raises:
        TimeNetConnectorError: If the columns are unknown or the file has no rows.
    """
    kind, filename = member.rsplit("/", 2)[-2:]
    factor = day.timestamp_factor_to_us(kind)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        header = next(csv.reader(stream), [])
    timestamp = "timestamp" if "timestamp" in header else "startTime"
    keys = [key for key in _KEYS if kind == "metric" and key in header]
    types = {field: _type(kind, field) for field in header}
    specs = {
        field: _spec(filename, field, dtype)
        for field, dtype in types.items()
        if field != timestamp and field not in keys
    }
    if timestamp not in types or (kind == "metric" and not keys) or not specs:
        raise TimeNetConnectorError(f"{member}: unsupported columns {header}")
    reader = pacsv.open_csv(
        path,
        read_options=pacsv.ReadOptions(block_size=16 << 20),
        parse_options=pacsv.ParseOptions(newlines_in_values=True),
        convert_options=pacsv.ConvertOptions(column_types=types, null_values=[""], strings_can_be_null=False),
    )
    db.register("incoming", reader)
    order = ", ".join([*keys, "unix_us", "row_id"])
    # The original row order is retained for events with the same timestamp.
    # ruff: ignore[hardcoded-sql-expression] (only fixed column names and unit factors are used)
    ordered = db.sql(f"""
        SELECT * EXCLUDE ({timestamp}, row_id), {timestamp} * {factor} AS unix_us
        FROM (SELECT *, row_number() OVER () AS row_id FROM incoming)
        ORDER BY {order}
    """)
    destination = (root / member).with_suffix(".parquet")
    destination.parent.mkdir(parents=True, exist_ok=True)
    slices = []
    batches = ordered.to_arrow_reader(batch_size=_EVENT_ROWS)
    # A metric series can cross a batch boundary. Each daily metric table fits in memory.
    tables = [batches.read_all()] if keys else (pa.Table.from_batches([batch]) for batch in batches)
    with pq.ParquetWriter(destination, batches.schema, compression="zstd") as writer:
        for index, rows in enumerate(tables):
            if not len(rows):
                continue
            slices.extend(_slices(member, index, rows, keys))
            writer.write_table(rows, row_group_size=len(rows))
    db.unregister("incoming")
    if not slices:
        raise TimeNetConnectorError(f"{member}: empty table")
    return _Table(f"{kind}/{filename}", specs, slices, factor)


def _record(day: RecordingDay, tables: list[_Table], load: _Load) -> Record:
    midnight = day.midnight_us
    origin = min(midnight, *(s.first for table in tables for s in table.slices))
    end = max(midnight + _DAY_US, max(s.last for table in tables for s in table.slices) + 1)
    if origin < midnight - _DAY_US or end > midnight + 2 * _DAY_US:
        raise TimeNetConnectorError(f"{day}: timestamps outside the expected date range")
    return Record(
        start_time=TimeOrigin(origin),
        time_span=TimeInterval.micros(0, end - origin),
        sources=[table.source(load, origin) for table in tables],
        metadata=asdict(day),
    )


@dataclass(frozen=True)
class _Input:
    path: Path
    member: str
    digest: str

    def prepare(self, db: duckdb.DuckDBPyConnection, day: RecordingDay, root: Path) -> _Table:
        try:
            with self.path.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != self.digest:
                    raise TimeNetDownloadError(f"{self.member}: checksum mismatch")
            return _stage(db, self.path, self.member, day, root)
        except (OSError, UnicodeError, csv.Error, duckdb.Error, pa.ArrowException) as exc:
            raise TimeNetConnectorError(f"Cannot prepare {self.member}: {exc}") from exc


class OpenRCATelemetryConnector(
    BaseHuggingFaceConnector,
    hf_repo="tracer-cloud/opensre",
    source_revision="07714872ea2cec77c13f9dec17a688e9df9621d1",
    source_files={member: member for member in _DIGESTS},
):
    """Builds one recording per OpenRCA deployment and day from its metric, log and trace files."""

    DIGESTS: ClassVar[Mapping[str, str]] = _DIGESTS

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Sorts each source file and builds one record per deployment and day.

        Returns:
            The daily recordings, without questions or labels.

        Raises:
            TimeNetConnectorError: If the input files differ from the pinned inventory.
        """
        if files.keys() != self.DIGESTS.keys():
            raise TimeNetConnectorError(f"Unexpected OpenRCA file inventory: {files.keys() ^ self.DIGESTS.keys()}")
        dataset = TimeFDataset(metadata=self.metadata())
        days: dict[RecordingDay, list[_Input]] = {}
        for member, digest in self.DIGESTS.items():
            try:
                system, relative = member.split("/telemetry/")
                day = RecordingDay(Deployment(system), relative.split("/")[0])
            except ValueError as exc:
                raise TimeNetConnectorError(f"Unknown OpenRCA deployment in {member}") from exc
            days.setdefault(day, []).append(_Input(files[member], member, digest))
        # Each build has its own files. They are kept alive by the lazy loaders.
        staging = TemporaryDirectory(prefix="openrca-")

        @lru_cache(maxsize=1)
        def load(member: str, index: int) -> pa.Table:
            with pq.ParquetFile((Path(staging.name) / member).with_suffix(".parquet")) as table:
                return table.read_row_group(index)

        # DuckDB would otherwise move data to a ".tmp" folder in the working directory.
        with duckdb.connect(config={"threads": 1, "temp_directory": staging.name}) as db:
            for day, members in days.items():
                tables = [member.prepare(db, day, Path(staging.name)) for member in members]
                dataset.add_record(_record(day, tables, load))
        return dataset


CONNECTOR = OpenRCATelemetryConnector
