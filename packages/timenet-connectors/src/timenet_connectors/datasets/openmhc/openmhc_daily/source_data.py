"""Read and check the minute-level days of a local OpenMHC release.

``processed/daily_hf`` holds one row per participant-day: a ``values`` matrix of 19 channels by
1440 minutes, the participant, the date, and per-day summaries. The rows are Hugging Face
``datasets`` Arrow files, which pyarrow reads directly, memory-mapped.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date, timedelta
import json
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError


MINUTES_PER_DAY = 1440
MARKER_FILE = "dataset_version.json"
"""The release root's marker, which names the variant (``xs`` or ``full``) and its revision."""
DAILY_DIR = Path("processed") / "daily_hf"

CHANNELS = (
    "hk_iphone:HKQuantityTypeIdentifierStepCount",
    "hk_iphone:HKQuantityTypeIdentifierDistanceWalkingRunning",
    "hk_iphone:HKQuantityTypeIdentifierFlightsClimbed",
    "hk_watch:HKQuantityTypeIdentifierStepCount",
    "hk_watch:HKQuantityTypeIdentifierDistanceWalkingRunning",
    "hk_watch:HKQuantityTypeIdentifierHeartRate",
    "hk_watch:HKQuantityTypeIdentifierActiveEnergyBurned",
    "sleep:asleep",
    "sleep:inbed",
    "workout:HKWorkoutActivityTypeWalking",
    "workout:HKWorkoutActivityTypeCycling",
    "workout:HKWorkoutActivityTypeRunning",
    "workout:HKWorkoutActivityTypeOther",
    "workout:HKWorkoutActivityTypeMixedMetabolicCardioTraining",
    "workout:HKWorkoutActivityTypeTraditionalStrengthTraining",
    "workout:HKWorkoutActivityTypeElliptical",
    "workout:HKWorkoutActivityTypeHighIntensityIntervalTraining",
    "workout:HKWorkoutActivityTypeFunctionalStrengthTraining",
    "workout:HKWorkoutActivityTypeYoga",
)
"""The 19 channels in the order of the ``values`` rows."""


def is_state(channel: str) -> bool:
    """Whether a channel is an on/off state (sleep or a workout type) rather than a quantity."""
    return channel.startswith(("sleep:", "workout:"))


def read_marker(root: Path) -> dict:
    """Read the release root's ``dataset_version.json``.

    Returns:
        The marker's fields, such as ``version`` and ``dataset_revision``.

    Raises:
        TimeNetConnectorError: If the marker is missing or not a JSON object.
    """
    path = root / MARKER_FILE
    try:
        marker = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise TimeNetConnectorError(f"{path}: cannot read the OpenMHC release marker ({error!r})") from error
    if not isinstance(marker, dict):
        raise TimeNetConnectorError(f"{path}: the OpenMHC release marker is not a JSON object")
    return marker


def read_splits(root: Path) -> dict[str, str]:
    """Map each participant to ``train``, ``validation`` or ``test`` from the release's split file.

    Returns:
        The split of each participant the file lists.

    Raises:
        TimeNetConnectorError: If ``splits/`` does not hold exactly one file, or it puts a participant in
            two splits.
    """
    files = sorted((root / "splits").glob("*.json"))
    if len(files) != 1:
        raise TimeNetConnectorError(f"expected one split file in {root / 'splits'}, found {len(files)}")
    splits = json.loads(files[0].read_text(encoding="utf-8"))
    split_of: dict[str, str] = {}
    for split in ("train", "validation", "test"):
        for participant in splits.get(split, []):
            if participant in split_of:
                raise TimeNetConnectorError(f"{files[0]}: participant {participant} is in two splits")
            split_of[participant] = split
    return split_of


def open_days(root: Path) -> pa.Table:
    """Open ``processed/daily_hf`` as one memory-mapped table, its shards in the order ``state.json`` lists.

    Returns:
        The table of all daily rows.

    Raises:
        TimeNetConnectorError: If the folder or a shard is missing, or the channels differ from ``CHANNELS``.
    """
    folder = root / DAILY_DIR
    try:
        state = json.loads((folder / "state.json").read_text(encoding="utf-8"))
        shards = [folder / entry["filename"] for entry in state["_data_files"]]
        tables = [pa.ipc.open_stream(pa.memory_map(str(shard))).read_all() for shard in shards]
    except (OSError, KeyError, json.JSONDecodeError, pa.ArrowInvalid) as error:
        raise TimeNetConnectorError(f"{folder}: cannot open the daily rows ({error!r})") from error
    table = pa.concat_tables(tables)
    for row in {0, table.num_rows - 1} if table.num_rows else ():
        names = table.column("channel_names")[row].as_py()
        if tuple(names) != CHANNELS:
            raise TimeNetConnectorError(f"{folder}: row {row} has channels {names}, expected {list(CHANNELS)}")
    return table


@dataclass(frozen=True)
class Run:
    """Consecutive days of one participant, which become one record."""

    participant: str
    first_day: date
    rows: tuple[int, ...]
    """The table rows of the days, in date order."""


def find_runs(table: pa.Table) -> list[Run]:
    """Group the rows into runs of consecutive days, per participant, in participant then date order.

    A participant's missing day ends a run. The release keeps only valid days, so most participants
    have several runs.

    Returns:
        The runs.

    Raises:
        TimeNetConnectorError: If a participant has two rows for one date.
    """
    participants = table.column("user_id").to_pylist()
    days = [date.fromisoformat(value[:10]) for value in table.column("date").to_pylist()]
    order = sorted(range(len(days)), key=lambda row: (participants[row], days[row]))
    runs: list[Run] = []
    current: list[int] = []
    for row in order:
        if current:
            previous = current[-1]
            same = participants[previous] == participants[row]
            if same and days[previous] == days[row]:
                raise TimeNetConnectorError(f"participant {participants[row]} has two rows for {days[row]}")
            if not (same and days[row] - days[previous] == timedelta(days=1)):
                runs.append(Run(participants[current[0]], days[current[0]], tuple(current)))
                current = []
        current.append(row)
    if current:
        runs.append(Run(participants[current[0]], days[current[0]], tuple(current)))
    return runs


def read_values(table: pa.Table, rows: Sequence[int]) -> np.ndarray:
    """Return the ``values`` of ``rows`` as float32 of shape (days, 19 channels, 1440 minutes).

    Raises:
        TimeNetConnectorError: If a row does not hold 19 by 1440 values.
    """
    # Take from each chunk on its own: a take across chunks concatenates the whole column first, and
    # the release has more values than 32-bit list offsets can address.
    chunks = table.column("values").chunks
    ends = np.cumsum([len(chunk) for chunk in chunks])
    wanted = np.asarray(rows, dtype=np.int64)
    chunk_of = np.searchsorted(ends, wanted, side="right")
    starts = ends - np.asarray([len(chunk) for chunk in chunks])
    days = np.empty((len(wanted), len(CHANNELS) * MINUTES_PER_DAY), dtype=np.float32)
    for index in np.unique(chunk_of):
        positions = np.flatnonzero(chunk_of == index)
        column = chunks[index].take(pa.array(wanted[positions] - starts[index], type=pa.int64()))
        if isinstance(column, pa.ExtensionArray):
            column = column.storage  # datasets stores Array2D as an extension over nested lists
        flat = column.flatten().flatten().to_numpy(zero_copy_only=False)
        if flat.size != len(positions) * days.shape[1]:
            raise TimeNetConnectorError(
                f"daily rows {list(rows)[:3]}...: values are not {len(CHANNELS)} by 1440 per day"
            )
        days[positions] = flat.reshape(len(positions), days.shape[1])
    return days.reshape(len(rows), len(CHANNELS), MINUTES_PER_DAY)
