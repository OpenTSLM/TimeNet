"""HEARTS test cases and identifiers for their tasks and records."""

from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Generic, NamedTuple, TypeVar

import numpy as np

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts.release import TaskDef


TaskDefT = TypeVar("TaskDefT", bound=TaskDef)


@dataclass(frozen=True)
class Case(Generic[TaskDefT]):
    """A HEARTS test case with its task definition and source values."""

    directory: str
    definition: TaskDefT
    index: int
    path: Path
    payload: dict[str, Any]

    @property
    def corpus(self) -> str:
        """The source dataset name, taken from the first part of the case's directory."""
        return self.directory.partition("/")[0]

    @property
    def task(self) -> str:
        """The task directory within the source dataset."""
        return self.directory.partition("/")[2]

    @property
    def id(self) -> str:
        """The identifier used as a prefix for the task and its records."""
        return f"hearts-{self.corpus}-{self.task}-{self.index:02d}"

    def subject(self, key: str = "subject_id") -> str:
        """The subject identifier is read from the given field.

        Returns:
            The identifier as supplied in the test case.

        Raises:
            TimeNetConnectorError: If the value is missing, blank, or not text.
        """
        value = self.payload.get(key)
        if not isinstance(value, str) or not value.strip():
            raise TimeNetConnectorError(f"HEARTS {self.id} needs a subject identifier in {key!r}")
        return value

    def at(self, keys: tuple[str, ...]) -> Any:
        """The value at the given sequence of keys is returned."""
        return nested_value(self.payload, keys)


def nested_value(payload: dict[str, Any], keys: tuple[str, ...]) -> Any:
    """Keys are followed from the outer dictionary to the requested value."""
    value: Any = payload
    for key in keys:
        value = value[key]
    return value


def iter_cases(root: Path, tasks: Mapping[str, TaskDefT]) -> Iterator[Case[TaskDefT]]:
    """Cases are read in the order of ``tasks``, then by numeric file name.

    Args:
        root: The directory of the HEARTS release.
        tasks: Task definitions keyed by directory.

    Yields:
        The cases from each task directory.

    Raises:
        TimeNetConnectorError: If a task directory is missing or contains no cases.
    """
    for directory, definition in tasks.items():
        folder = root / directory
        if not folder.is_dir():
            raise TimeNetConnectorError(f"HEARTS task directory {folder} is missing")
        paths = sorted(folder.glob("*.pkl"), key=lambda item: int(item.stem))
        if not paths:
            raise TimeNetConnectorError(f"HEARTS task directory {folder} has no cases")
        for path in paths:
            yield Case(directory, definition, int(path.stem), path, load_payload(str(path)))


class FrameTimes(NamedTuple):
    """Timestamps in microseconds, marked as local clock times or elapsed times."""

    values_us: np.ndarray
    wall_clock: bool


def frame_times_us(frame: Any, column: str, *, numeric_unit_us: int | None = None) -> FrameTimes:
    """Frame times are converted to integer microseconds.

    Args:
        frame: The data frame from the case.
        column: The name of the time column.
        numeric_unit_us: The number of microseconds in one unit of a numeric time column.
            ``None`` means that the column must hold dates and times, or durations.

    Returns:
        One value per row and a flag for local clock times.

    Raises:
        TimeNetConnectorError: If the time column is empty or contains invalid or missing values,
            or if a numeric column has no unit.
    """
    values = frame[column].to_numpy()
    if not len(values):
        raise TimeNetConnectorError(f"HEARTS frame time column {column!r} has no values")
    if values.dtype.kind == "O":
        try:
            values = values.astype("datetime64[us]")
        except (TypeError, ValueError) as error:
            raise TimeNetConnectorError(f"Invalid local timestamp in {column!r}") from error
    if values.dtype.kind in "Mm":
        if np.isnat(values).any():
            raise TimeNetConnectorError(f"HEARTS frame time column {column!r} has missing values")
        wall_clock = values.dtype.kind == "M"
        unit = "datetime64[us]" if wall_clock else "timedelta64[us]"
        return FrameTimes(values.astype(unit).astype(np.int64), wall_clock)
    if numeric_unit_us is None:
        raise TimeNetConnectorError(f"HEARTS column {column!r} holds numbers, but its layout declares no time unit")
    if values.dtype.kind not in "iuf" or not np.isfinite(values).all():
        raise TimeNetConnectorError(f"HEARTS column {column!r} must contain finite numbers")
    return FrameTimes(np.rint(values * numeric_unit_us).astype(np.int64), False)


def local_timestamp_us(value: Any) -> int:
    """Local dates and times are read in microseconds without assigning a time zone.

    Returns:
        The local timestamp in microseconds.

    Raises:
        TimeNetConnectorError: If the timestamp is missing or invalid.
    """
    try:
        timestamp = np.datetime64(str(value), "us")
    except ValueError as error:
        raise TimeNetConnectorError(f"Invalid HEARTS local timestamp {value!r}") from error
    if np.isnat(timestamp):
        raise TimeNetConnectorError("Missing HEARTS local timestamp")
    return int(timestamp.astype(np.int64))
