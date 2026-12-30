"""The PAMAP2 connector: people who did everyday, household and sport activities with three motion units on the body.

Each source file is one session of one participant. It becomes four Records on one shared clock: one for each motion
unit, and one for the heart rate monitor.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import partial
from pathlib import Path
import tempfile
from typing import Self
import zipfile

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, ClassificationTask, TimeInterval, TimeOrigin
from timenet_connectors.datasets.uci.pamap2.activities import ACTIVITY, ActivityStretch
from timenet_connectors.datasets.uci.pamap2.source_files import (
    HEART_RATE,
    MOTION_CHANNELS,
    MOTION_UNITS,
    RELEASED_FILES,
    ROW_US,
    SAMPLE_RATE_HZ,
    UNIT_CHANNELS,
    MotionReader,
    MotionUnit,
    Recording,
    SourceFile,
)
from timenet_connectors.download import ensure_archive


ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/231/pamap2+physical+activity+monitoring.zip"
ARCHIVE_SHA256 = "76b3580bd5a804121f507717cb498c66a312ef5c774f4a78ac470e6558add352"
RELEASE_FOLDER = "PAMAP2_Dataset"
"""The archive holds a second archive with this name, which holds a folder with this name."""

WINDOW_ROWS = 6 * SAMPLE_RATE_HZ
PROMPT = "Which activity is the person doing?"

MOTION_DEVICE = "Colibri wireless inertial measurement unit (Trivisio)"
HEART_RATE_DEVICE = "BM-CS5SR heart rate monitor (BM innovations)"
_MOTION_CHANNEL_NAMES = frozenset(channel.name for channel in MOTION_CHANNELS)


@dataclass(frozen=True)
class SessionRecords:
    """The Records of one source file, which share one clock."""

    file: SourceFile
    recording: Recording
    motion: tuple[Record, ...]
    """One Record for each motion unit."""
    heart_rate: Record

    @classmethod
    def from_file(cls, file: SourceFile, reader: MotionReader) -> Self:
        """Create the Records of a source file. The values of the motion units are read when they are needed.

        Returns:
            The Records, not yet added to a dataset.
        """
        recording = file.read_recording()
        origin = TimeOrigin()

        def create_record(source: Source, device: list[Annotation]) -> Record:
            return Record(
                sources=[source],
                start_time=origin,
                time_span=TimeInterval.micros(recording.first_row_us, recording.time_of_row(recording.n_rows)),
                metadata={"file": file.name},
                annotations=[
                    *device,
                    Annotation("session", value=file.session.lower()),
                    *file.participant.describe(),
                    *_describe_activities(recording),
                ],
            )

        return cls(
            file=file,
            recording=recording,
            motion=tuple(
                create_record(
                    Source(f"Motion unit: {unit.name}", signals=_create_motion_signals(file, recording, unit, reader)),
                    [Annotation("device", value=MOTION_DEVICE), Annotation("placement", value=unit.placement)],
                )
                for unit in MOTION_UNITS
            ),
            heart_rate=create_record(
                Source("Heart rate monitor", signals=[_create_heart_rate_signal(recording)]),
                [Annotation("device", value=HEART_RATE_DEVICE)],
            ),
        )

    def create_tasks(self) -> Iterator[ClassificationTask]:
        """Cut each labelled stretch into windows and ask for the activity, once for each motion unit.

        Windows start at the start of a stretch and do not overlap. The rest of a stretch gets no task. All windows
        have the same length, because the length of a stretch can give the activity away.

        Yields:
            The tasks of the first motion unit in time order, then those of the next one.
        """
        for record in self.motion:
            # The temperature is left out, because it does not measure the movement.
            motion_signals = tuple(signal for signal in record.walk_signals() if signal.name in _MOTION_CHANNEL_NAMES)
            context = [
                *(annotation for annotation in record.annotations if annotation.key == "placement"),
                *(annotation for signal in motion_signals for annotation in signal.annotations),
            ]
            for stretch in self.recording.stretches:
                for first_row in _find_windows(stretch):
                    start_us = self.recording.time_of_row(first_row)
                    yield ClassificationTask(
                        inputs=[record],
                        prompt=PROMPT,
                        scope=TimeInterval.micros(
                            start_us, start_us + WINDOW_ROWS * ROW_US, time_series=motion_signals
                        ),
                        input_annotations=context,
                        targets=stretch.name,
                        label_set=ACTIVITY,
                        split=self.file.participant.split,
                    )


def _find_windows(stretch: ActivityStretch) -> range:
    """Return the first row of each window that fits in a stretch."""
    return range(stretch.first_row, stretch.end_row - WINDOW_ROWS + 1, WINDOW_ROWS)


def _describe_activities(recording: Recording) -> Iterator[Annotation]:
    """Create one ``activity`` interval for each labelled stretch.

    Yields:
        The intervals in time order.
    """
    for stretch in recording.stretches:
        span = TimeInterval.micros(recording.time_of_row(stretch.first_row), recording.time_of_row(stretch.end_row))
        yield Annotation("activity", value=stretch.name, span=span)


def _create_motion_signals(
    file: SourceFile, recording: Recording, unit: MotionUnit, reader: MotionReader
) -> Iterator[Signal]:
    """Create the Signals of a motion unit, which start at the first time stamp of the file.

    Yields:
        The temperature, then the motion channels in file order.
    """
    time_axis = RegularAxis.from_rate_hz(SAMPLE_RATE_HZ, offset_us=recording.first_row_us)
    for channel in UNIT_CHANNELS:
        column = unit.column(channel)
        yield Signal.from_loader(
            spec=channel.spec,
            time_axis=time_axis,
            name=channel.name,
            loader=partial(reader.read_values, file, column),
            n_values=recording.n_rows,
            null_count=recording.n_missing[column],
            annotations=[Annotation("description", value=channel.description)],
        )


def _create_heart_rate_signal(recording: Recording) -> Signal:
    """Create the heart rate Signal with the time of each reading.

    The source file writes ``NaN`` in the rows between two readings. These rows are not missing readings, because the
    monitor is slower than the motion units.

    Returns:
        The Signal.
    """
    signal = Signal.from_irregular(
        recording.heart_rate.values_bpm,
        time_offsets_us=recording.heart_rate.time_offsets_us,
        spec=HEART_RATE,
        name="heart_rate",
    )
    signal.annotate(Annotation("description", value="Heart rate of the person"))
    return signal


class Pamap2Connector(BaseConnector[list[SourceFile]]):
    """Connector for the PAMAP2 Physical Activity Monitoring dataset."""

    async def download_async(self, cache_dir: Path) -> list[SourceFile]:  # ruff: ignore[no-self-use]
        """Download the archive once, and extract the archive inside it.

        Args:
            cache_dir: The directory that holds the extracted files.

        Returns:
            Every recording of the release, sorted by path.

        Raises:
            TimeNetConnectorError: If the extracted folder does not hold exactly the files of the release.
        """
        root = await ensure_archive(ARCHIVE_URL, cache_dir, filename="pamap2.zip", sha256=ARCHIVE_SHA256)
        release = root / RELEASE_FOLDER
        if not release.exists():
            # The rename at the end makes sure that a stopped extraction leaves no incomplete folder behind.
            with tempfile.TemporaryDirectory(dir=root) as directory:
                with zipfile.ZipFile(root / f"{RELEASE_FOLDER}.zip") as archive:
                    archive.extractall(directory)
                (Path(directory) / RELEASE_FOLDER).rename(release)
        files = [SourceFile.from_path(path) for path in sorted(release.glob("*/*.dat"))]
        if differences := {file.name for file in files} ^ set(RELEASED_FILES):
            raise TimeNetConnectorError(f"{release}: missing or unexpected files {sorted(differences)}")
        return files

    def convert(self, files: list[SourceFile]) -> TimeFDataset:
        """Create the Records of each file, and a task for each window and motion unit.

        Args:
            files: The source files from :meth:`download_async`.

        Returns:
            The dataset, which creates its tasks when they are written.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        reader = MotionReader()
        sessions = [SessionRecords.from_file(file, reader) for file in files]
        for session in sessions:
            for record in (*session.motion, session.heart_rate):
                dataset.add_record(record)

        def create_tasks() -> Iterator[ClassificationTask]:
            for session in sessions:
                yield from session.create_tasks()

        dataset.set_task_stream((ClassificationTask,), create_tasks)
        return dataset


CONNECTOR = Pamap2Connector
