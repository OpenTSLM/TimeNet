"""The text files of PAMAP2: their columns, and how to read and check them.

Each file holds one session of one participant, with 54 columns that are separated by a space. There is one row for
every 10 ms. Section II.1 of ``readme.pdf`` in the release documents the columns.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
import re
from typing import Self

import numpy as np
import pint
import pyarrow as pa
import pyarrow.csv as pa_csv

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.datasets.uci.pamap2.activities import (
    ACTIVITY_BY_ID,
    UNLABELLED,
    ActivityStretch,
    find_stretches,
)
from timenet_connectors.datasets.uci.pamap2.participants import PARTICIPANT_BY_NUMBER, Participant


SAMPLE_RATE_HZ = 100
ROW_US = 10_000


def _create_spec(quantity: str, name: str, unit: pint.Unit) -> TimeSeriesSpec:
    return TimeSeriesSpec(
        spec_type=quantity,
        name=name,
        unit_value=unit,
        dtype="float64",
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The wireless link lost the readings of the motion unit for this row.",
        ),
    )


ACCELERATION = _create_spec("acceleration", "Acceleration", ureg.meter / ureg.second**2)
ANGULAR_VELOCITY = _create_spec("angular_velocity", "Angular velocity", ureg.radian / ureg.second)
MAGNETIC_FIELD = _create_spec("magnetic_field", "Magnetic field", ureg.microtesla)
TEMPERATURE = _create_spec("temperature", "Temperature", ureg.degC)
HEART_RATE = TimeSeriesSpec(spec_type="heart_rate", name="Heart rate", unit_value=ureg.bpm, dtype="int16")


@dataclass(frozen=True)
class Channel:
    """One channel of a motion unit."""

    name: str
    spec: TimeSeriesSpec
    description: str


def _along_each_axis(sensor: str, spec: TimeSeriesSpec, description: str) -> tuple[Channel, ...]:
    return tuple(Channel(f"{sensor}_{axis}", spec, description.format(axis=axis)) for axis in "xyz")


TEMPERATURE_CHANNEL = Channel("temperature", TEMPERATURE, "Temperature that the motion unit measures")
MOTION_CHANNELS = (
    *_along_each_axis(
        "accelerometer_16g",
        ACCELERATION,
        "Acceleration along the {axis} axis of the motion unit, including gravity, from the sensor with a range of ±16 g",
    ),
    *_along_each_axis(
        "accelerometer_6g",
        ACCELERATION,
        "Acceleration along the {axis} axis of the motion unit, including gravity, from the sensor with a range of ±6 g. "
        "It cuts off stronger impacts",
    ),
    *_along_each_axis("gyroscope", ANGULAR_VELOCITY, "Angular velocity around the {axis} axis of the motion unit"),
    *_along_each_axis("magnetometer", MAGNETIC_FIELD, "Magnetic field along the {axis} axis of the motion unit"),
)
UNIT_CHANNELS = (TEMPERATURE_CHANNEL, *MOTION_CHANNELS)
"""The first 13 of the 17 columns of a motion unit, in file order."""
_ORIENTATION_COLUMNS = tuple(f"orientation_{number}" for number in range(4))
"""The last four columns of a motion unit. The study calls them invalid, so the connector does not read them."""


@dataclass(frozen=True)
class MotionUnit:
    """One of the three motion units that each person wore."""

    name: str
    """The name of the unit in ``readme.pdf``."""
    placement: str

    def column(self, channel: Channel) -> str:
        """The column of the source file that holds a channel of this unit."""
        return f"{self.name}_{channel.name}"

    @property
    def columns(self) -> tuple[str, ...]:
        """The 17 columns of the unit in the source file."""
        names = (*(channel.name for channel in UNIT_CHANNELS), *_ORIENTATION_COLUMNS)
        return tuple(f"{self.name}_{name}" for name in names)


MOTION_UNITS = (
    MotionUnit("hand", "over the wrist of the dominant arm"),
    MotionUnit("chest", "on the chest"),
    MotionUnit("ankle", "on the ankle of the dominant side"),
)

_TIMESTAMP = "timestamp"
_ACTIVITY = "activity_id"
_HEART_RATE = "heart_rate"
COLUMNS = (_TIMESTAMP, _ACTIVITY, _HEART_RATE, *(column for unit in MOTION_UNITS for column in unit.columns))
"""The 54 columns of a source file. The files have no header."""
SIGNAL_COLUMNS = tuple(unit.column(channel) for unit in MOTION_UNITS for channel in UNIT_CHANNELS)
_COLUMN_TYPES = {
    **dict.fromkeys(COLUMNS, pa.float64()),
    _ACTIVITY: pa.int16(),
    _HEART_RATE: pa.int16(),
}


class Session(StrEnum):
    """The part of the study that a file belongs to, which is the folder that holds the file."""

    PROTOCOL = "Protocol"
    """The twelve activities that each participant was asked to do, in a fixed order."""
    OPTIONAL = "Optional"
    """Activities of daily life that some participants did in addition."""


RELEASED_FILES = (
    *(f"{Session.OPTIONAL}/subject{number}.dat" for number in (101, 105, 106, 108, 109)),
    *(f"{Session.PROTOCOL}/subject{number}.dat" for number in range(101, 110)),
)
"""All recordings of the release, sorted by path."""


@dataclass(frozen=True)
class HeartRateReadings:
    """The readings of the heart rate monitor, which measured about nine times per second."""

    values_bpm: np.ndarray
    time_offsets_us: np.ndarray


@dataclass(frozen=True)
class Recording:
    """The content of a source file, without the values of the motion units."""

    n_rows: int
    first_row_us: int
    """The time stamp of the first row. No file starts at 0."""
    stretches: tuple[ActivityStretch, ...]
    heart_rate: HeartRateReadings
    n_missing: dict[str, int]
    """The number of missing readings in each column of the motion units."""

    def time_of_row(self, row: int) -> int:
        """Return the time stamp of a row in microseconds."""
        return self.first_row_us + row * ROW_US


@dataclass(frozen=True)
class SourceFile:
    """One text file of the release, such as ``Protocol/subject101.dat``."""

    path: Path
    session: Session
    participant: Participant

    @classmethod
    def from_path(cls, path: Path) -> Self:
        """Find the session and the participant from the path of a file.

        Returns:
            The file.

        Raises:
            TimeNetConnectorError: If the folder or the participant is unknown.
        """
        match = re.fullmatch(r"subject(\d+)\.dat", path.name)
        if match is None or match[1] not in PARTICIPANT_BY_NUMBER:
            raise TimeNetConnectorError(f"{path}: the file name does not name a participant of the study")
        if path.parent.name not in set(Session):
            raise TimeNetConnectorError(f"{path}: unknown session {path.parent.name!r}")
        return cls(path, Session(path.parent.name), PARTICIPANT_BY_NUMBER[match[1]])

    @property
    def name(self) -> str:
        """The folder and the file name. File names alone repeat in the two folders."""
        return f"{self.path.parent.name}/{self.path.name}"

    def read_recording(self) -> Recording:
        """Read the times, the activities and the heart rate, and count the missing motion readings.

        Returns:
            The recording.

        Raises:
            TimeNetConnectorError: If the file cannot be parsed, the rows are not 10 ms apart, a motion reading is
                not a finite number, or an activity is unknown.
        """
        table = self.read_columns([_TIMESTAMP, _ACTIVITY, _HEART_RATE, *SIGNAL_COLUMNS])
        first_row_us = self._read_start(table[_TIMESTAMP])
        for column in SIGNAL_COLUMNS:
            if not np.isfinite(table[column].drop_null().to_numpy()).all():
                raise TimeNetConnectorError(f"{self.name}: a reading of {column} is not a finite number")
        heart_rate = table[_HEART_RATE].combine_chunks()
        rows_with_heart_rate = np.flatnonzero(heart_rate.is_valid().to_numpy(zero_copy_only=False))
        return Recording(
            n_rows=table.num_rows,
            first_row_us=first_row_us,
            stretches=self._read_stretches(table[_ACTIVITY]),
            heart_rate=HeartRateReadings(
                values_bpm=heart_rate.drop_null().to_numpy(),
                time_offsets_us=first_row_us + rows_with_heart_rate * ROW_US,
            ),
            n_missing={column: table[column].null_count for column in SIGNAL_COLUMNS},
        )

    def read_columns(self, columns: Sequence[str]) -> pa.Table:
        """Read some columns of the file, with a null for each ``NaN``.

        Returns:
            One row for each row of the file.

        Raises:
            TimeNetConnectorError: If a row does not have 54 columns, or a value has the wrong type.
        """
        try:
            return pa_csv.read_csv(
                self.path,
                read_options=pa_csv.ReadOptions(column_names=COLUMNS),
                parse_options=pa_csv.ParseOptions(delimiter=" "),
                convert_options=pa_csv.ConvertOptions(
                    include_columns=list(columns), column_types=_COLUMN_TYPES, null_values=["NaN"]
                ),
            )
        except pa.ArrowInvalid as error:
            raise TimeNetConnectorError(f"{self.name}: {error}") from error

    def _read_start(self, timestamps: pa.ChunkedArray) -> int:
        """Check that the rows are 10 ms apart, and convert the first time stamp.

        Returns:
            The first time stamp in microseconds.

        Raises:
            TimeNetConnectorError: If a time stamp is missing or is not 10 ms after the one before it.
        """
        seconds = timestamps.to_numpy()
        # A missing time stamp is a NaN here, and it differs from every expected time.
        expected = seconds[0] + np.arange(len(seconds)) / SAMPLE_RATE_HZ
        wrong_rows = np.flatnonzero(~np.isclose(seconds, expected, rtol=0, atol=1e-6))
        if len(wrong_rows):
            row = int(wrong_rows[0])
            raise TimeNetConnectorError(
                f"{self.name}, row {row + 1}: the time stamp {seconds[row]} does not follow at 10 ms steps"
            )
        return round(seconds[0] * SAMPLE_RATE_HZ) * ROW_US

    def _read_stretches(self, activity_ids: pa.ChunkedArray) -> tuple[ActivityStretch, ...]:
        """Check the activity of each row, and group the rows by activity.

        Returns:
            The labelled stretches in time order.

        Raises:
            TimeNetConnectorError: If a row has no activity ID, or an ID that the study does not define.
        """
        # A missing ID becomes a NaN here, which is not a known ID either.
        ids = activity_ids.to_numpy()
        unknown_rows = np.flatnonzero(~np.isin(ids, [UNLABELLED, *ACTIVITY_BY_ID]))
        if len(unknown_rows):
            row = int(unknown_rows[0])
            raise TimeNetConnectorError(f"{self.name}, row {row + 1}: unknown activity ID {ids[row]}")
        return find_stretches(ids)


class MotionReader:
    """Read the values of the motion units when they are needed.

    Each file is up to 200 MB of text and holds 39 Signals. The reader keeps the last file that it parsed, so that the
    Signals of one file do not parse it again and again.
    """

    def __init__(self) -> None:
        self._file: SourceFile | None = None
        self._table: pa.Table | None = None

    def read_values(self, file: SourceFile, column: str) -> pa.Array:
        """Read all values of one column, with nulls for missing readings.

        Returns:
            One value for each row of the file.
        """
        if self._table is None or self._file != file:
            self._table = None  # Release the last file before the next one is read.
            self._table = file.read_columns(SIGNAL_COLUMNS)
            self._file = file
        return self._table[column].combine_chunks()
