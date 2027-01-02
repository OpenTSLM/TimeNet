"""The connector for the activity recordings of Shoaib et al. (2014).

Ten people wore five phones at the same time while they did seven activities. Each recording of each
phone becomes one Record, and the tasks ask for the activity in windows of 6 seconds.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache, partial
from importlib import import_module
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.csv as pa_csv

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, ClassificationTask, LabelSet, Split, TimeInterval, TimeOrigin
from timenet_connectors.datasets.utwente.shoaib.joints import JOINT_LINES
from timenet_connectors.datasets.utwente.shoaib.sensors import CHANNELS, DEVICE, POSITIONS, Position
from timenet_connectors.download import Artifact, download_files


ARCHIVE_URL = "https://www.utwente.nl/en/eemcs/ps/dataset-folder/sensors-activity-recognition-dataset-shoaib.rar"
ARCHIVE_SHA256 = "61d5dcc5ed9c78321a983667c608e4fcf594d3edab7d1cfc7fffae66218e05c2"

PARTICIPANTS = range(1, 11)
VALIDATION_PARTICIPANTS = frozenset({7})
TEST_PARTICIPANTS = frozenset({9, 10})
"""The participants of a split are fixed by hand. Everybody did all seven activities, so every split has all
of them. Participant 8 is in the training split, because only this person wore the belt phone the other way up."""

ACTIVITY_BY_LABEL = {
    "walking": "walking",
    "standing": "standing",
    "jogging": "jogging",
    "sitting": "sitting",
    "biking": "biking",
    "upstairs": "walking upstairs",
    "downstairs": "walking downstairs",
}
"""The activity of each label, in the order in which every file has them."""
_MISSPELLED_LABEL = (8, "upsatirs")
"""The file of participant 8 spells ``upstairs`` this way."""

ACTIVITY = LabelSet(
    list(ACTIVITY_BY_LABEL.values()),
    annotations=[
        Annotation("name", value="activity"),
        Annotation("description", value="The activity of a person who wears a phone."),
    ],
)

RATE_HZ = 50
WINDOW_SECONDS = 6
_WINDOW_ROWS = WINDOW_SECONDS * RATE_HZ
SAMPLED_AT_50_HZ = RegularAxis.from_rate_hz(RATE_HZ)

ROWS_PER_ACTIVITY = 9_000
"""Each participant did each activity for 3 minutes."""

PROMPT = "Which activity is the person doing?"

FIRST_DATA_LINE = 3
"""The line of the first reading in a file, after two header lines."""

# Each phone has a column of time stamps, its channels, and an empty column. After the last phone, the
# column without a name holds the activity label instead.
_HEADER_LINES = (
    ",".join(position.header + "," * (len(CHANNELS) + 1) for position in POSITIONS),
    ",".join(",".join(["time_stamp", *(channel.header for channel in CHANNELS), ""]) for _ in POSITIONS),
)
_LABEL_COLUMN = "label"
_COLUMN_NAMES = [
    f"{position.header}/{column}"
    for position in POSITIONS
    for column in ("time_stamp", *(channel.header for channel in CHANNELS), "empty")
]
_COLUMN_NAMES[-1] = _LABEL_COLUMN
_COLUMN_TYPES = {
    **{f"{position.header}/{channel.header}": pa.float64() for position in POSITIONS for channel in CHANNELS},
    _LABEL_COLUMN: pa.string(),
}


@dataclass(frozen=True)
class Stretch:
    """Consecutive rows of a file with one activity."""

    activity: str
    first_row: int
    n_rows: int


@dataclass(frozen=True)
class ParticipantFile:
    """The CSV file of one participant, with the readings of all five phones side by side."""

    root: Path
    participant: int

    @property
    def path(self) -> Path:
        """The path of the CSV file."""
        return self.root / f"Participant_{self.participant}.csv"

    @property
    def split(self) -> Split:
        """The split of the participant."""
        if self.participant in VALIDATION_PARTICIPANTS:
            return Split.VALIDATION
        if self.participant in TEST_PARTICIPANTS:
            return Split.TEST
        return Split.TRAIN

    def find_stretches(self) -> list[Stretch]:
        """Find the rows of each activity.

        Returns:
            The stretches in the order of the file.

        Raises:
            TimeNetConnectorError: If a label is unknown.
        """
        labels = _read_table(self.path)[_LABEL_COLUMN].to_numpy()
        starts = [0, *(np.flatnonzero(labels[1:] != labels[:-1]) + 1).tolist()]
        stretches = []
        for start, stop in zip(starts, [*starts[1:], len(labels)], strict=True):
            label = labels[start]
            if (self.participant, label) == _MISSPELLED_LABEL:
                label = "upstairs"
            if label not in ACTIVITY_BY_LABEL:
                raise TimeNetConnectorError(f"{self.path}, line {start + FIRST_DATA_LINE}: unknown label {label!r}")
            stretches.append(Stretch(ACTIVITY_BY_LABEL[label], start, stop - start))
        return stretches

    def check_layout(self) -> None:
        """Check that the file has every activity once, in the usual order and with all its rows.

        The joints between recordings are known by their line, so a missing row or another order would move them.

        Raises:
            TimeNetConnectorError: If the activities, their order or their number of rows differ from the release.
        """
        found = [(stretch.activity, stretch.n_rows) for stretch in self.find_stretches()]
        if found != [(activity, ROWS_PER_ACTIVITY) for activity in ACTIVITY_BY_LABEL.values()]:
            rows = ", ".join(f"{n_rows} rows of {activity}" for activity, n_rows in found)
            order = ", ".join(ACTIVITY_BY_LABEL.values())
            raise TimeNetConnectorError(
                f"{self.path}: expected {ROWS_PER_ACTIVITY} rows of each activity in the order {order}, found {rows}"
            )

    def find_recordings(self) -> Iterator[Stretch]:
        """Split each stretch at the joints between separate recordings.

        Yields:
            The recordings in the order of the file.
        """
        joints = [line - FIRST_DATA_LINE for line in JOINT_LINES[self.participant]]
        for stretch in self.find_stretches():
            end = stretch.first_row + stretch.n_rows
            starts = [stretch.first_row, *(row for row in joints if stretch.first_row < row < end)]
            for start, stop in zip(starts, [*starts[1:], end], strict=True):
                yield Stretch(stretch.activity, start, stop - start)

    def read_channel(self, position: Position, header: str, first_row: int, n_rows: int) -> pa.Array:
        """Read consecutive values of one channel of one phone.

        Returns:
            One value for each row.
        """
        column = _read_table(self.path)[f"{position.header}/{header}"]
        return column.slice(first_row, n_rows).combine_chunks()


@lru_cache(maxsize=1)
def _read_table(path: Path) -> pa.Table:
    """Read the channels and the labels of a file. The cache holds the last file, for the Signals that share it.

    Returns:
        One column for each channel of each phone, and the label column.

    Raises:
        TimeNetConnectorError: If the columns differ from the release, a line is empty, or a reading is missing or
            not a finite number.
    """
    with path.open(encoding="ascii") as lines:
        for number, expected in enumerate(_HEADER_LINES, start=1):
            if (found := next(lines, "").rstrip("\r\n")) != expected:
                raise TimeNetConnectorError(f"{path}, line {number}: unexpected header {found!r}")
    try:
        table = pa_csv.read_csv(
            path,
            read_options=pa_csv.ReadOptions(skip_rows=len(_HEADER_LINES), column_names=_COLUMN_NAMES),
            parse_options=pa_csv.ParseOptions(ignore_empty_lines=False),
            convert_options=pa_csv.ConvertOptions(column_types=_COLUMN_TYPES, include_columns=list(_COLUMN_TYPES)),
        )
    except pa.ArrowInvalid as error:
        raise TimeNetConnectorError(f"{path}: {error}") from error
    for name, column in zip(table.column_names, table.columns, strict=True):
        if name != _LABEL_COLUMN and len(rows := np.flatnonzero(~np.isfinite(column.to_numpy()))):
            line = int(rows[0]) + FIRST_DATA_LINE
            raise TimeNetConnectorError(f"{path}, line {line}: no finite number in column {name}")
    return table


def _create_record(file: ParticipantFile, recording: Stretch, position: Position) -> Record:
    """Create the Record of one phone in one recording. The values are read when they are needed.

    Each Record has its own time origin, because the phones of a recording are not in step. Their Records
    have the same ``file`` and ``first_line`` in the metadata.

    Returns:
        The Record, not yet added to a dataset.
    """
    signals = [
        Signal.from_loader(
            spec=channel.spec,
            time_axis=SAMPLED_AT_50_HZ,
            name=channel.name,
            loader=partial(file.read_channel, position, channel.header, recording.first_row, recording.n_rows),
            n_values=recording.n_rows,
            annotations=[Annotation("description", value=channel.description)],
        )
        for channel in CHANNELS
    ]
    return Record(
        start_time=TimeOrigin(),
        sources=[Source("Phone", signals=signals)],
        metadata={"file": file.path.name, "first_line": recording.first_row + FIRST_DATA_LINE},
        annotations=[
            Annotation("placement", value=position.placement),
            Annotation("device", value=DEVICE),
            Annotation("activity", value=recording.activity),
            Annotation("subject_ids", value=[f"participant_{file.participant}"]),
            Annotation("sex", value="male"),
            Annotation("age_band", value="25-30", description="The age range of all participants in years."),
        ],
    )


def _create_tasks(record: Record, recording: Stretch, split: Split) -> Iterator[ClassificationTask]:
    """Create one task for each complete window of a recording.

    Yields:
        The tasks in time order. Each one selects the placement of the phone and the description of each Signal.
    """
    context = [annotation for annotation in record.annotations if annotation.key == "placement"]
    context += [annotation for signal in record.walk_signals() for annotation in signal.annotations]
    for window in range(recording.n_rows // _WINDOW_ROWS):
        start = window * WINDOW_SECONDS
        yield ClassificationTask(
            inputs=[record],
            scope=TimeInterval.seconds(start, start + WINDOW_SECONDS),
            prompt=PROMPT,
            input_annotations=context,
            targets=recording.activity,
            label_set=ACTIVITY,
            split=split,
        )


def _extract_files(archive_path: Path, files: list[ParticipantFile]) -> None:
    """Extract the files that are not on disk yet. The library checks each one against the checksum in the archive.

    Raises:
        TimeNetConnectorError: If the RAR library is missing, or a file is damaged or not in the archive.
    """
    try:
        rarfile = import_module("unrar.cffi.rarfile")
    except ImportError as error:
        raise TimeNetConnectorError(
            "reading the RAR archive needs unrar2-cffi, declared in the connector's requirements.txt. "
            "Run the build without --no-isolation, or install it yourself"
        ) from error
    archive = rarfile.RarFile(archive_path)
    for file in files:
        if file.path.exists():
            continue
        member = f"{file.root.name}/{file.path.name}"
        try:
            content = archive.read(member)
        except Exception as error:
            raise TimeNetConnectorError(f"{archive_path}: cannot extract {member}: {error}") from error
        file.root.mkdir(parents=True, exist_ok=True)
        partial_path = file.path.with_suffix(".part")
        partial_path.write_bytes(content)
        partial_path.replace(file.path)


class ShoaibConnector(BaseConnector[list[ParticipantFile]]):
    """Connector for the Sensors Activity dataset of the Pervasive Systems group."""

    async def download_async(self, cache_dir: Path) -> list[ParticipantFile]:  # ruff: ignore[no-self-use]
        """Download the release and extract the file of each participant once.

        Args:
            cache_dir: The directory that holds the archive and the extracted files.

        Returns:
            One file for each participant.

        Raises:
            TimeNetConnectorError: If a file cannot be extracted or lacks rows.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by the helpers
        archive_path = cache_dir / "shoaib.rar"
        await download_files([Artifact(ARCHIVE_URL, archive_path, sha256=ARCHIVE_SHA256)])
        files = [ParticipantFile(cache_dir / "DataSet", participant) for participant in PARTICIPANTS]
        _extract_files(archive_path, files)
        for file in files:
            file.check_layout()
        return files

    def convert(self, files: list[ParticipantFile]) -> TimeFDataset:
        """Create one Record for each phone in each recording, and its tasks.

        Args:
            files: The files from :meth:`download_async`.

        Returns:
            The populated dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for file in files:
            for recording in file.find_recordings():
                for position in POSITIONS:
                    record = dataset.add_record(_create_record(file, recording, position))
                    dataset.add_tasks(list(_create_tasks(record, recording, file.split)))
        return dataset


CONNECTOR = ShoaibConnector
