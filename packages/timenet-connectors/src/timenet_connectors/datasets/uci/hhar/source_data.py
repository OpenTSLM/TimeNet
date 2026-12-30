"""Read the four CSV files of the HHAR activity experiment.

Each row is one reading of one sensor. All rows of a participant and a device are next to each other. They
are sorted by arrival time, and readings that arrived together can be in the wrong order. The ``Index``
column has the original order.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pa_csv

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.uci.hhar.devices import DEVICES, Delivery, Device, Sensor, get_delivery


PARTICIPANTS = tuple("abcdefghi")
AXES = ("x", "y", "z")

NO_ACTIVITY = "null"
ACTIVITY_BY_CODE = {
    "bike": "biking",
    "sit": "sitting",
    "stand": "standing",
    "walk": "walking",
    "stairsup": "walking upstairs",
    "stairsdown": "walking downstairs",
}
"""The activities of the study, by the name in the ``gt`` column."""
_LABELS = (NO_ACTIVITY, *ACTIVITY_BY_CODE)

_COLUMN_TYPES = {
    "Index": pa.int64(),
    "Arrival_Time": pa.int64(),
    "Creation_Time": pa.int64(),
    **dict.fromkeys(AXES, pa.float64()),
    "User": pa.string(),
    "Model": pa.string(),
    "Device": pa.string(),
    "gt": pa.string(),
}
_BLOCK_BYTES = 32 * 1024 * 1024
_FIRST_DATA_ROW = 2
"""The line of the first reading in a file, after the header."""


@dataclass(frozen=True)
class SourceFile:
    """One CSV file inside the archive of the activity experiment."""

    path: str
    sensor: Sensor


SOURCE_FILES = (
    SourceFile("Activity recognition exp/Phones_accelerometer.csv", Sensor.ACCELEROMETER),
    SourceFile("Activity recognition exp/Phones_gyroscope.csv", Sensor.GYROSCOPE),
    SourceFile("Activity recognition exp/Watch_accelerometer.csv", Sensor.ACCELEROMETER),
    SourceFile("Activity recognition exp/Watch_gyroscope.csv", Sensor.GYROSCOPE),
)


@dataclass(frozen=True)
class SensorLog:
    """All readings of one sensor of one device for one participant, in the order of the ``Index`` column."""

    participant: str
    device: Device
    sensor: Sensor
    arrival_ms: np.ndarray
    """When the application received each reading, in Unix milliseconds. The clock was set by NTP."""
    creation_ns: np.ndarray
    """When the device made each reading, in nanoseconds of its own clock."""
    axes: tuple[np.ndarray, np.ndarray, np.ndarray]
    """The x, y and z values."""
    labels: np.ndarray
    """The ``gt`` label of each reading, as a position in :data:`_LABELS`."""

    @property
    def delivery(self) -> Delivery:
        """How the readings reached the application that stamped the arrival time and the label."""
        return get_delivery(self.participant, self.device)

    def get_activity(self, reading: int) -> str | None:
        """Return the activity of a reading, or ``None`` if it has no activity."""
        return ACTIVITY_BY_CODE.get(_LABELS[self.labels[reading]])


@dataclass(frozen=True)
class _Block:
    """Consecutive rows of a file with the same participant and device."""

    participant: str
    device: Device
    columns: dict[str, np.ndarray]


def read_sensor_logs(archive: Path) -> Iterator[SensorLog]:
    """Read every sensor log of the activity experiment.

    The function reads each file once, in blocks, straight from the archive.

    Args:
        archive: The zip file ``Activity recognition exp.zip``.

    Yields:
        The logs in the order of the files.
    """
    with ZipFile(archive) as contents:
        for file in SOURCE_FILES:
            yield from _read_file(contents, file)


def _read_file(contents: ZipFile, file: SourceFile) -> Iterator[SensorLog]:
    """Read the sensor logs of one file.

    Yields:
        One log for each participant and device.

    Raises:
        TimeNetConnectorError: If the rows of a participant and a device are in more than one place.
    """
    finished: set[tuple[str, str]] = set()
    blocks: list[_Block] = []
    for block in _read_blocks(contents, file):
        if blocks and (blocks[0].participant, blocks[0].device) != (block.participant, block.device):
            yield _create_log(file, blocks)
            finished.add((blocks[0].participant, blocks[0].device.name))
            blocks = []
        if (block.participant, block.device.name) in finished:
            raise TimeNetConnectorError(
                f"{file.path}: the rows of user {block.participant} and device {block.device.name} are not together"
            )
        blocks.append(block)
    if blocks:
        yield _create_log(file, blocks)


def _read_blocks(contents: ZipFile, file: SourceFile) -> Iterator[_Block]:
    """Read a file in parts that each belong to one participant and device.

    Yields:
        The parts in file order.

    Raises:
        TimeNetConnectorError: If the columns, a name, a label or a value is not as expected.
    """
    first_row = _FIRST_DATA_ROW
    with contents.open(file.path) as stream:
        try:
            reader = pa_csv.open_csv(
                stream,
                read_options=pa_csv.ReadOptions(block_size=_BLOCK_BYTES),
                convert_options=pa_csv.ConvertOptions(column_types=_COLUMN_TYPES, null_values=[""]),
            )
            if reader.schema.names != list(_COLUMN_TYPES):
                raise TimeNetConnectorError(f"{file.path}: unexpected columns {reader.schema.names}")
            for batch in reader:
                yield from _split_batch(file, batch, first_row)
                first_row += batch.num_rows
        except pa.ArrowInvalid as error:
            raise TimeNetConnectorError(f"{file.path}: unreadable after row {first_row}: {error}") from error


def _split_batch(file: SourceFile, batch: pa.RecordBatch, first_row: int) -> Iterator[_Block]:
    """Check the rows of a batch and split them by participant and device.

    Yields:
        The parts in file order.

    Raises:
        TimeNetConnectorError: If the model of a row does not match its device.
    """
    for name in _COLUMN_TYPES:
        if batch[name].null_count:
            row = first_row + pc.index(batch[name].is_null(), True).as_py()
            raise TimeNetConnectorError(f"{file.path}, row {row}: no value in column {name!r}")
    participants = _encode(file, batch, "User", PARTICIPANTS, first_row)
    devices = _encode(file, batch, "Device", tuple(device.name for device in DEVICES), first_row)
    models = _encode(file, batch, "Model", tuple(device.model for device in DEVICES[::2]), first_row)
    # The two units of a model are next to each other in DEVICES.
    if (mismatch := devices // 2 != models).any():
        raise TimeNetConnectorError(
            f"{file.path}, row {first_row + mismatch.argmax()}: the model is not that of the device"
        )
    columns = {name: batch[name].to_numpy() for name in ("Index", "Arrival_Time", "Creation_Time", *AXES)}
    for axis in AXES:
        if not (finite := np.isfinite(columns[axis])).all():
            raise TimeNetConnectorError(
                f"{file.path}, row {first_row + finite.argmin()}: {axis} is not a finite number"
            )
    columns["gt"] = _encode(file, batch, "gt", _LABELS, first_row)
    changes = np.flatnonzero((np.diff(participants) != 0) | (np.diff(devices) != 0)) + 1
    for start, stop in zip([0, *changes], [*changes, batch.num_rows], strict=True):
        yield _Block(
            participant=PARTICIPANTS[participants[start]],
            device=DEVICES[devices[start]],
            columns={name: values[start:stop] for name, values in columns.items()},
        )


def _encode(file: SourceFile, batch: pa.RecordBatch, column: str, names: tuple[str, ...], first_row: int) -> np.ndarray:
    """Replace the names in a column by their positions in ``names``.

    Returns:
        One position for each row.

    Raises:
        TimeNetConnectorError: If a row has a name that is not in ``names``.
    """
    encoded = batch[column].dictionary_encode()
    found = encoded.dictionary.to_pylist()
    for name in found:
        if name not in names:
            row = first_row + pc.index(batch[column], name).as_py()
            raise TimeNetConnectorError(f"{file.path}, row {row}: unknown {column} {name!r}")
    return np.array([names.index(name) for name in found], dtype=np.int8)[encoded.indices.to_numpy()]


def _create_log(file: SourceFile, blocks: list[_Block]) -> SensorLog:
    """Join the blocks of one participant and device, and put the readings into the order of ``Index``.

    Returns:
        The log.

    Raises:
        TimeNetConnectorError: If ``Index`` does not count the readings from 0 without gaps.
    """
    columns = {name: np.concatenate([block.columns[name] for block in blocks]) for name in blocks[0].columns}
    order = np.argsort(columns["Index"], kind="stable")
    if not np.array_equal(columns["Index"][order], np.arange(len(order))):
        raise TimeNetConnectorError(
            f"{file.path}: the Index of user {blocks[0].participant} and device {blocks[0].device.name} "
            "does not count the readings from 0"
        )
    x, y, z = (columns[axis][order] for axis in AXES)
    return SensorLog(
        participant=blocks[0].participant,
        device=blocks[0].device,
        sensor=file.sensor,
        arrival_ms=columns["Arrival_Time"][order],
        creation_ns=columns["Creation_Time"][order],
        axes=(x, y, z),
        labels=columns["gt"][order],
    )
