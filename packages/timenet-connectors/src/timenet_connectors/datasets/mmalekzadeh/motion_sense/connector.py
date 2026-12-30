"""The MotionSense connector: motion of a phone in the front trouser pocket during six activities.

Each of the 24 participants made 15 recordings, and each recording has one activity. Each recording becomes
one Record, or two if rows are missing inside it. Tasks ask for the activity in windows of 6 seconds.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache, partial
from pathlib import Path
from typing import Literal

import numpy as np
import pyarrow as pa
import pyarrow.csv as pa_csv
from pydantic import Field

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, ClassificationTask, LabelSet, Split, TimeInterval
from timenet_connectors.datasets.mmalekzadeh.motion_sense.channels import CHANNELS, Channel
from timenet_connectors.download import Artifact, download_files, ensure_archive
from timenet_connectors.sources.readers import CsvDataReader, DataRow


_SOURCE_COMMIT = "261cb0d60611a049ab38127738e42cc510ed50f4"
_DATA_URL = f"https://raw.githubusercontent.com/mmalekzadeh/motion-sense/{_SOURCE_COMMIT}/data"
_RECORDINGS_ARCHIVE = "A_DeviceMotion_data.zip"
_RECORDINGS_SHA256 = "bc632abddbb1e92db31daa7b740710bc8f756f90febe385e6f1dc32ff8d92285"
_RECORDINGS_FOLDER = "A_DeviceMotion_data"
"""The folder of the recordings, inside the archive."""
_PARTICIPANTS_FILE = "data_subjects_info.csv"
_PARTICIPANTS_SHA256 = "851a195377ca832ef3ecd78f33bfb639fe546c8f388f1da41bf90cc53fa8e946"

_ACTIVITY_BY_PREFIX = {
    "dws": "walking downstairs",
    "ups": "walking upstairs",
    "wlk": "walking",
    "jog": "jogging",
    "sit": "sitting",
    "std": "standing",
}
ACTIVITIES = LabelSet(list(_ACTIVITY_BY_PREFIX.values()), annotations=[Annotation("name", value="activity")])
TRIALS = (
    "dws_1",
    "dws_2",
    "dws_11",
    "ups_3",
    "ups_4",
    "ups_12",
    "wlk_7",
    "wlk_8",
    "wlk_15",
    "jog_9",
    "jog_16",
    "sit_5",
    "sit_13",
    "std_6",
    "std_14",
)
"""The folders of the archive. A name holds the activity and the number of the trial."""

_LABEL_PROBLEM = Annotation(
    "label_problem",
    value=(
        "The activity is the label of the source and is probably wrong. The gait and the turns of this recording fit "
        "the other direction on the stairs."
    ),
)
_COPIED_RECORDING = Annotation(
    "recording_problem",
    value="This recording is a copy of sit_5/sub_1. The real recording of this trial is probably missing in the source.",
)
RECORDINGS_WITHOUT_TASKS = {
    "dws_2/sub_9": _LABEL_PROBLEM,
    "ups_3/sub_9": _LABEL_PROBLEM,
    "sit_13/sub_1": _COPIED_RECORDING,
}
"""Recordings with a problem in the source, and the annotation that describes it. The README gives the evidence."""

FIRST_ROW_AFTER_GAP = {"jog_9/sub_19": 2831}
"""Recordings in which rows are missing without a mark, and the first row after the gap. The length of the gap is
unknown. The README gives the evidence."""

VALIDATION_PARTICIPANTS = frozenset({7, 14, 20})
"""One woman and two men, chosen by hand from the participants that the authors use for training."""
TEST_PARTICIPANTS = frozenset({5, 10, 12, 22})
"""The two women and two men whom the authors hold out in their evaluation on unseen people. Their notebooks
list them as 4, 9, 11 and 21, because they count from 0."""

SAMPLED_AT_50_HZ = RegularAxis.from_rate_hz(50)
WINDOW_S = 6
_WINDOW_ROWS = WINDOW_S * 50

CLASSIFICATION_PROMPT = "Which activity is the person doing?"

_ROW_NUMBER = ""
"""The name of the first column, which numbers the rows from 0."""
_COLUMN_TYPES = {_ROW_NUMBER: pa.int64(), **{channel.column: pa.float64() for channel in CHANNELS}}


class Participant(DataRow):
    """One row of ``data_subjects_info.csv``."""

    code: int = Field(alias="\ufeffcode")
    """The number of the participant. The file starts with a byte order mark, which is part of the column name."""
    weight_kg: int = Field(alias="weight")
    height_cm: int = Field(alias="height")
    age_years: int = Field(alias="age")
    gender: Literal["0", "1"]
    """0 for female and 1 for male."""

    @property
    def split(self) -> Split:
        """The split of all recordings of the participant."""
        if self.code in VALIDATION_PARTICIPANTS:
            return Split.VALIDATION
        if self.code in TEST_PARTICIPANTS:
            return Split.TEST
        return Split.TRAIN

    def describe(self) -> Iterator[Annotation]:
        """Create the annotations that describe the participant.

        Yields:
            The participant number, then sex, age, height and weight.
        """
        yield Annotation("subject_ids", value=[f"sub_{self.code}"])
        yield Annotation("sex", value="male" if self.gender == "1" else "female")
        yield Annotation("age", value=self.age_years, unit="year")
        yield Annotation("height", value=self.height_cm, unit="centimeter")
        yield Annotation("weight", value=self.weight_kg, unit="kilogram")


@dataclass(frozen=True)
class RecordingFile:
    """The file of one trial of one participant, such as ``dws_1/sub_1.csv``."""

    path: Path
    participant: Participant

    @property
    def name(self) -> str:
        """The trial and the participant, such as ``dws_1/sub_1``."""
        return f"{self.path.parent.name}/{self.path.stem}"

    @property
    def activity(self) -> str:
        """The activity in the name of the trial."""
        return _ACTIVITY_BY_PREFIX[self.path.parent.name.split("_")[0]]

    def find_parts(self) -> list[range]:
        """Find the rows without a gap. Recordings in :data:`FIRST_ROW_AFTER_GAP` have two such parts.

        Returns:
            The rows of each part.
        """
        n_rows = len(_read_table(self.path))
        first_row_after_gap = FIRST_ROW_AFTER_GAP.get(self.name)
        if first_row_after_gap is None:
            return [range(n_rows)]
        return [range(first_row_after_gap), range(first_row_after_gap, n_rows)]

    def read_channel(self, channel: Channel, rows: range) -> pa.Array:
        """Read consecutive values of one channel.

        Returns:
            One value for each row.
        """
        return _read_table(self.path)[channel.column].slice(rows.start, len(rows)).combine_chunks()

    def create_record(self, rows: range) -> Record:
        """Create the Record of a part of the recording. The values are read when they are needed.

        Args:
            rows: The rows of the part.

        Returns:
            The Record, not yet added to a dataset.
        """
        signals = [
            Signal.from_loader(
                spec=channel.spec,
                time_axis=SAMPLED_AT_50_HZ,
                name=channel.name,
                loader=partial(self.read_channel, channel, rows),
                n_values=len(rows),
                annotations=[Annotation("description", value=channel.description)],
            )
            for channel in CHANNELS
        ]
        problems = [RECORDINGS_WITHOUT_TASKS[self.name]] if self.name in RECORDINGS_WITHOUT_TASKS else []
        return Record(
            sources=[Source("iPhone 6s", signals=signals)],
            metadata={"recording": self.name, "first_row": rows.start},
            annotations=[
                Annotation("device", value="Apple iPhone 6s"),
                Annotation("placement", value="front trouser pocket"),
                *self.participant.describe(),
                Annotation("activity", value=self.activity),
                *problems,
            ],
        )

    def create_tasks(self, record: Record) -> Iterator[ClassificationTask]:
        """Create a task for each full window of 6 seconds, counted from the start of the Record.

        Recordings in :data:`RECORDINGS_WITHOUT_TASKS` get no task.

        Yields:
            The tasks in time order.
        """
        if self.name in RECORDINGS_WITHOUT_TASKS:
            return
        signals = list(record.walk_signals())
        input_annotations = [
            *(annotation for annotation in record.annotations if annotation.key == "placement"),
            *(annotation for signal in signals for annotation in signal.annotations),
        ]
        for window in range(signals[0].n_values // _WINDOW_ROWS):
            yield ClassificationTask(
                inputs=[record],
                scope=TimeInterval.seconds(window * WINDOW_S, (window + 1) * WINDOW_S),
                prompt=CLASSIFICATION_PROMPT,
                input_annotations=input_annotations,
                targets=self.activity,
                label_set=ACTIVITIES,
                split=self.participant.split,
            )


@lru_cache(maxsize=1)
def _read_table(path: Path) -> pa.Table:
    """Read and check a recording file. The cache holds the last file, for the Signals that share it.

    Returns:
        One row for each sample.

    Raises:
        TimeNetConnectorError: If the file is missing or cannot be parsed, the columns or the row numbers differ from
            the release, or a value is missing or not a finite number.
    """
    try:
        table = pa_csv.read_csv(path, convert_options=pa_csv.ConvertOptions(column_types=_COLUMN_TYPES))
    except (OSError, pa.ArrowException) as exc:
        raise TimeNetConnectorError(f"{path}: {exc}") from exc
    if table.column_names != list(_COLUMN_TYPES):
        raise TimeNetConnectorError(f"{path}: unexpected columns {table.column_names}")
    for column in table.column_names:
        if len(rows := np.flatnonzero(~np.isfinite(table[column].to_numpy()))):
            raise TimeNetConnectorError(f"{path}: no finite value of {column!r} in row {rows[0]}")
    if len(rows := np.flatnonzero(table[_ROW_NUMBER].to_numpy() != np.arange(len(table)))):
        raise TimeNetConnectorError(f"{path}: unexpected row number in row {rows[0]}")
    return table


class MotionSenseConnector(BaseConnector[Path]):
    """Connector for the DeviceMotion recordings of MotionSense."""

    async def download_async(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """Download the participant table, and download and extract the recordings.

        Args:
            cache_dir: The directory for the files.

        Returns:
            The directory that holds the participant table and the folder of the recordings.
        """
        await download_files(
            [Artifact(f"{_DATA_URL}/{_PARTICIPANTS_FILE}", cache_dir / _PARTICIPANTS_FILE, sha256=_PARTICIPANTS_SHA256)]
        )
        return await ensure_archive(f"{_DATA_URL}/{_RECORDINGS_ARCHIVE}", cache_dir, sha256=_RECORDINGS_SHA256)

    def convert(self, root: Path, /) -> TimeFDataset:
        """Create the Records of each recording, and their tasks.

        Args:
            root: The directory from :meth:`download_async`.

        Returns:
            The populated dataset.

        Raises:
            TimeNetConnectorError: If the recordings of a trial do not match the participants, or a file breaks an
                assumption.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        participants = list(CsvDataReader(root / _PARTICIPANTS_FILE, Participant).iter_rows())
        expected = sorted(f"sub_{participant.code}" for participant in participants)
        for trial in TRIALS:
            found = sorted(path.stem for path in (root / _RECORDINGS_FOLDER / trial).glob("*.csv"))
            if found != expected:
                raise TimeNetConnectorError(f"{trial} has recordings of {found}, but the participants are {expected}")
            for participant in participants:
                path = root / _RECORDINGS_FOLDER / trial / f"sub_{participant.code}.csv"
                recording = RecordingFile(path, participant)
                for rows in recording.find_parts():
                    record = dataset.add_record(recording.create_record(rows))
                    dataset.add_tasks(list(recording.create_tasks(record)))
        return dataset


CONNECTOR = MotionSenseConnector
