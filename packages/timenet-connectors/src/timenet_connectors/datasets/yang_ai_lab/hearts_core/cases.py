"""Read HEARTS cases and describe their reusable record identities."""

from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, NamedTuple

import numpy as np

from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.pickles import load_payload
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import (
    US_PER_MINUTE,
    TaskDef,
)


@dataclass(frozen=True)
class Case:
    """One pinned test case and its task definition."""

    directory: str
    definition: TaskDef
    index: int
    path: Path
    payload: dict[str, Any]

    @property
    def corpus(self) -> str:
        """The top-level source corpus name."""
        return self.directory.partition("/")[0]

    @property
    def task(self) -> str:
        """The task directory within the corpus."""
        return self.directory.partition("/")[2]

    @property
    def id(self) -> str:
        """The stable prefix used by this case's records and task."""
        return f"hearts-{self.corpus}-{self.task}-{self.index:02d}"

    def subject(self, key: str = "subject_id") -> str:
        """The subject is read from the specified field of the source case.

        Returns:
            The original identifier.

        Raises:
            TimeFFormatError: If the identifier is missing or blank.
        """
        value = self.payload.get(key)
        if not isinstance(value, str) or not value.strip():
            raise TimeFFormatError(f"HEARTS {self.id} needs a subject identifier in {key!r}")
        return value

    def at(self, keys: tuple[str, ...]) -> Any:
        """Return the payload value at a nested key path."""
        return nested_value(self.payload, keys)


def nested_value(payload: dict[str, Any], keys: tuple[str, ...]) -> Any:
    """The path is followed from the root of a case payload."""
    value: Any = payload
    for key in keys:
        value = value[key]
    return value


def iter_cases(root: Path, tasks: Mapping[str, TaskDef]) -> Iterator[Case]:
    """Yield loaded cases in task-directory and numeric-file order.

    Args:
        root: Root of the pinned HEARTS snapshot.
        tasks: The connector's task definitions.

    Yields:
        Each matching case.

    Raises:
        TimeFFormatError: If an expected task directory is missing or empty.
    """
    for directory, definition in tasks.items():
        folder = root / directory
        if not folder.is_dir():
            raise TimeFFormatError(f"HEARTS task directory {folder} is missing")
        paths = sorted(folder.glob("*.pkl"), key=lambda item: int(item.stem))
        if not paths:
            raise TimeFFormatError(f"HEARTS task directory {folder} has no cases")
        for path in paths:
            yield Case(directory, definition, int(path.stem), path, load_payload(str(path)))


class FrameTimes(NamedTuple):
    """The time origin is local for wall clocks and relative for elapsed times."""

    values_us: np.ndarray
    wall_clock: bool


def frame_times_us(frame: Any, column: str) -> FrameTimes:
    """Read a frame's time column as whole microseconds.

    Returns:
        One microsecond value per row, and whether the values are naive wall-clock datetimes.

    Raises:
        TimeFFormatError: If the time column is empty or contains a missing time.
    """
    values = frame[column].to_numpy()
    if not len(values):
        raise TimeFFormatError(f"HEARTS frame time column {column!r} has no values")
    if values.dtype.kind == "O":
        try:
            values = values.astype("datetime64[us]")
        except (TypeError, ValueError) as error:
            raise TimeFFormatError(f"Invalid local timestamp in {column!r}") from error
    if values.dtype.kind in "Mm":
        if np.isnat(values).any():
            raise TimeFFormatError(f"HEARTS frame time column {column!r} has missing values")
        wall_clock = values.dtype.kind == "M"
        unit = "datetime64[us]" if wall_clock else "timedelta64[us]"
        return FrameTimes(values.astype(unit).astype(np.int64), wall_clock)
    if values.dtype.kind not in "iuf" or not np.isfinite(values).all():
        raise TimeFFormatError(f"HEARTS column {column!r} must contain finite minutes")
    return FrameTimes(np.rint(values * US_PER_MINUTE).astype(np.int64), False)


def local_timestamp_us(value: Any) -> int:
    """A local date and time is read in microseconds without assigning a time zone.

    Returns:
        Microseconds on the local calendar.

    Raises:
        TimeFFormatError: If the timestamp is missing or invalid.
    """
    try:
        timestamp = np.datetime64(str(value), "us")
    except ValueError as error:
        raise TimeFFormatError(f"Invalid HEARTS local timestamp {value!r}") from error
    if np.isnat(timestamp):
        raise TimeFFormatError("Missing HEARTS local timestamp")
    return int(timestamp.astype(np.int64))
