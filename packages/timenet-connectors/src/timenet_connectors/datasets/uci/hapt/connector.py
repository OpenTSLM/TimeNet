"""The HAPT connector: recordings of a phone on the waist, labelled with activities and postural transitions.

HAPT is the "Smartphone-Based Recognition of Human Activities and Postural Transitions" dataset. Its
``RawData`` folder has two files for each experiment, one for the accelerometer and one for the gyroscope,
and one table with the labels of all experiments. Each experiment becomes one Record.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
import re
from typing import Self

import numpy as np
import pyarrow as pa
import pyarrow.csv as pa_csv

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    US_PER_S,
    Annotation,
    ClassificationTask,
    Label,
    LabelSet,
    Split,
    TimeInterval,
    TimeSeriesSpec,
    ureg,
)
from timenet_connectors.download import ensure_archive


ARCHIVE_URL = (
    "https://archive.ics.uci.edu/static/public/341/"
    "smartphone+based+recognition+of+human+activities+and+postural+transitions.zip"
)
ARCHIVE_SHA256 = "4ac4ae064227c07045a99551876b54d204837e995e298b6488559e209b3deb09"
LABELS_FILE = "labels.txt"

SAMPLE_RATE_HZ = 50
SAMPLE_PERIOD_US = US_PER_S // SAMPLE_RATE_HZ
WINDOW_SAMPLES = 6 * SAMPLE_RATE_HZ
"""All tasks have windows of the same length, because the length of a stretch often gives the activity away."""

TEST_USERS = frozenset({2, 4, 9, 10, 12, 13, 18, 20, 24})
"""The nine people of ``Test/subject_id_test.txt``."""
VALIDATION_USERS = frozenset({7, 17, 27})
"""Every tenth person from number 7 on. All three are in the official training split."""
USERS = range(1, 31)

PROMPT = "Which activity is the person doing?"

ACTIVITY_BY_CODE = {
    1: "walking",
    2: "walking upstairs",
    3: "walking downstairs",
    4: "sitting",
    5: "standing",
    6: "lying",
}
TRANSITION_BY_CODE = {
    7: "stand-to-sit",
    8: "sit-to-stand",
    9: "sit-to-lie",
    10: "lie-to-sit",
    11: "stand-to-lie",
    12: "lie-to-stand",
}
"""The codes come from ``activity_labels.txt``, and the names from the text of ``README.txt``."""
LABEL_BY_CODE = ACTIVITY_BY_CODE | TRANSITION_BY_CODE

ACTIVITY = LabelSet(
    [Label(name=name) for name in ACTIVITY_BY_CODE.values()], annotations=[Annotation("name", value="activity")]
)


@dataclass(frozen=True)
class Sensor:
    """One of the two motion sensors of the phone. Its files have one column for each axis."""

    name: str
    file_prefix: str
    spec: TimeSeriesSpec
    axis_descriptions: tuple[str, str, str]
    """What the x, y and z columns measure."""


_UPRIGHT = "points up while the person stands"
_LEVEL = "is roughly horizontal while the person stands"

ACCELEROMETER = Sensor(
    name="accelerometer",
    file_prefix="acc",
    spec=TimeSeriesSpec(
        spec_type="acceleration", name="Acceleration", unit_value=ureg.standard_gravity, dtype="float64"
    ),
    axis_descriptions=(
        f"Acceleration with gravity along the x axis of the phone, which {_UPRIGHT}",
        f"Acceleration with gravity along the y axis of the phone, which {_LEVEL}",
        f"Acceleration with gravity along the z axis of the phone, which {_LEVEL}",
    ),
)
GYROSCOPE = Sensor(
    name="gyroscope",
    file_prefix="gyro",
    spec=TimeSeriesSpec(
        spec_type="angular_velocity",
        name="Angular velocity",
        unit_value=ureg.radian / ureg.second,
        dtype="float64",
    ),
    axis_descriptions=(
        f"Angular velocity around the x axis of the phone, which {_UPRIGHT}",
        f"Angular velocity around the y axis of the phone, which {_LEVEL}",
        f"Angular velocity around the z axis of the phone, which {_LEVEL}",
    ),
)
AXES = ("x", "y", "z")
_AT_50_HZ = RegularAxis.from_rate_hz(SAMPLE_RATE_HZ)


@dataclass(frozen=True)
class LabelledStretch:
    """One row of ``labels.txt``: consecutive samples of an experiment with one label."""

    line: int
    experiment: int
    user: int
    code: int
    first_sample: int
    """The number of the first sample. The source counts samples from 1."""
    last_sample: int
    """The number of the last sample, which still belongs to the stretch."""

    @classmethod
    def from_line(cls, line: int, text: str) -> Self:
        """Parse one row of the label table.

        Returns:
            The stretch.

        Raises:
            TimeNetConnectorError: If the row is not five numbers, or its label is unknown.
        """
        try:
            experiment, user, code, first_sample, last_sample = map(int, text.split())
        except ValueError as error:
            raise TimeNetConnectorError(f"{LABELS_FILE}:{line}: expected five numbers, got {text!r}") from error
        if code not in LABEL_BY_CODE:
            raise TimeNetConnectorError(f"{LABELS_FILE}:{line}: unknown activity {code}")
        return cls(line, experiment, user, code, first_sample, last_sample)

    @property
    def label(self) -> str:
        """The name of the activity or transition."""
        return LABEL_BY_CODE[self.code]

    @property
    def span(self) -> TimeInterval:
        """The stretch on the timeline of the Record, from its first sample to one period after its last."""
        return _sample_span(self.first_sample - 1, self.last_sample)

    def cut_windows(self) -> Iterator[TimeInterval]:
        """Cut the stretch into task windows from its start. A shorter rest at the end is left out.

        Yields:
            The windows of an activity in time order. Transitions have none.
        """
        if self.code not in ACTIVITY_BY_CODE:
            return
        for start in range(self.first_sample - 1, self.last_sample - WINDOW_SAMPLES + 1, WINDOW_SAMPLES):
            yield _sample_span(start, start + WINDOW_SAMPLES)


def _sample_span(start: int, end: int) -> TimeInterval:
    """Return the time of the samples from index ``start`` up to but not including ``end``."""
    return TimeInterval.micros(start * SAMPLE_PERIOD_US, end * SAMPLE_PERIOD_US)


@dataclass(frozen=True)
class Experiment:
    """One continuous recording of one person, with the rows of the label table that belong to it."""

    raw_data: Path
    number: int
    user: int
    stretches: tuple[LabelledStretch, ...]

    @property
    def name(self) -> str:
        """The part of the file names that both sensors share, such as ``exp01_user01``."""
        return f"exp{self.number:02d}_user{self.user:02d}"

    @property
    def split(self) -> Split:
        """The split of the person."""
        if self.user in TEST_USERS:
            return Split.TEST
        if self.user in VALIDATION_USERS:
            return Split.VALIDATION
        return Split.TRAIN

    def create_record(self) -> Record:
        """Read the two sensor files and create the Record, with the labels as annotations.

        Returns:
            The Record, not yet added to a dataset.

        Raises:
            TimeNetConnectorError: If the sensors have different numbers of samples, or a label does not fit.
        """
        accelerometer, gyroscope = self._read_readings(ACCELEROMETER), self._read_readings(GYROSCOPE)
        if len(accelerometer) != len(gyroscope):
            raise TimeNetConnectorError(
                f"{self.name}: {len(accelerometer)} accelerometer rows but {len(gyroscope)} gyroscope rows"
            )
        self._check_stretches(len(accelerometer))
        return Record(
            sources=[
                Source(
                    "Phone",
                    signals=[
                        *_create_signals(ACCELEROMETER, accelerometer),
                        *_create_signals(GYROSCOPE, gyroscope),
                    ],
                )
            ],
            metadata={"experiment": self.name},
            annotations=[
                Annotation("placement", value="waist"),
                Annotation("device", value="Samsung Galaxy S II"),
                Annotation("subject_ids", value=[str(self.user)]),
                *(Annotation("activity", value=stretch.label, span=stretch.span) for stretch in self.stretches),
            ],
        )

    def create_tasks(self, record: Record) -> Iterator[ClassificationTask]:
        """Ask for the activity of each window.

        Yields:
            The tasks in time order.
        """
        input_annotations = [
            *(annotation for annotation in record.annotations if annotation.key == "placement"),
            *(annotation for signal in record.walk_signals() for annotation in signal.annotations),
        ]
        for stretch in self.stretches:
            for window in stretch.cut_windows():
                yield ClassificationTask(
                    inputs=[record],
                    scope=window,
                    prompt=PROMPT,
                    input_annotations=input_annotations,
                    targets=stretch.label,
                    label_set=ACTIVITY,
                    split=self.split,
                )

    def _read_readings(self, sensor: Sensor) -> pa.Table:
        """Read one sensor file, which has a row for each sample and no header."""
        path = self.raw_data / f"{sensor.file_prefix}_{self.name}.txt"
        try:
            readings = pa_csv.read_csv(
                path,
                # A single thread, because pyarrow otherwise leaves the row number out of its errors.
                read_options=pa_csv.ReadOptions(column_names=AXES, use_threads=False),
                parse_options=pa_csv.ParseOptions(delimiter=" ", ignore_empty_lines=False),
                convert_options=pa_csv.ConvertOptions(column_types=dict.fromkeys(AXES, pa.float64()), null_values=[]),
            )
        except pa.ArrowInvalid as error:
            raise TimeNetConnectorError(f"{path.name}: {error}") from error
        for axis in AXES:
            if len(bad_rows := np.flatnonzero(~np.isfinite(readings[axis].to_numpy()))):
                raise TimeNetConnectorError(f"{path.name}:{bad_rows[0] + 1}: {axis} is not a finite number")
        return readings

    def _check_stretches(self, n_samples: int) -> None:
        """Raise if the labels name another person, overlap, or lie outside the recording."""
        previous_end = 0
        for stretch in self.stretches:
            where = f"{LABELS_FILE}:{stretch.line}"
            if stretch.user != self.user:
                raise TimeNetConnectorError(f"{where}: user {stretch.user} does not match the files of {self.name}")
            if not previous_end < stretch.first_sample <= stretch.last_sample <= n_samples:
                raise TimeNetConnectorError(
                    f"{where}: samples {stretch.first_sample} to {stretch.last_sample} overlap the previous label "
                    f"or lie outside the {n_samples} samples of {self.name}"
                )
            previous_end = stretch.last_sample


def _create_signals(sensor: Sensor, readings: pa.Table) -> Iterator[Signal]:
    """Create the Signals of the three axes of a sensor."""
    for axis, description in zip(AXES, sensor.axis_descriptions, strict=True):
        yield Signal(
            spec=sensor.spec,
            name=f"{sensor.name}_{axis}",
            data=readings[axis].to_numpy(),
            time_axis=_AT_50_HZ,
            annotations=[Annotation("description", value=description)],
        )


_EXPERIMENT_NAME = re.compile(r"exp(\d{2})_user(\d{2})")


def _find_users(raw_data: Path) -> dict[int, int]:
    """Find the experiments in the names of the sensor files, such as ``acc_exp01_user01.txt``.

    Returns:
        The person of each experiment, by the number of the experiment.

    Raises:
        TimeNetConnectorError: If a name has another form, an experiment lacks one of its two files, or two
            people have the same experiment number.
    """
    acceleration, rotation = (
        {path.stem.removeprefix(f"{sensor.file_prefix}_") for path in raw_data.glob(f"{sensor.file_prefix}_*.txt")}
        for sensor in (ACCELEROMETER, GYROSCOPE)
    )
    if unpaired := sorted(acceleration ^ rotation):
        raise TimeNetConnectorError(f"{raw_data}: only one of the two sensor files exists for {', '.join(unpaired)}")
    users: dict[int, int] = {}
    for name in sorted(acceleration):
        match = _EXPERIMENT_NAME.fullmatch(name)
        if match is None or int(match[2]) not in USERS:
            raise TimeNetConnectorError(f"{name}: expected expXX_userYY with a user from 1 to 30")
        number, user = int(match[1]), int(match[2])
        if number in users:
            raise TimeNetConnectorError(f"{name}: experiment {number} also has files of user {users[number]}")
        users[number] = user
    return users


def read_experiments(raw_data: Path) -> list[Experiment]:
    """Find the experiments of the ``RawData`` folder and read their labels, but not their sensor files.

    Returns:
        The experiments in the order of their numbers.

    Raises:
        TimeNetConnectorError: If the label table and the sensor files name different experiments, or a
            person is not one of the 30 volunteers.
    """
    users = _find_users(raw_data)
    stretches: dict[int, list[LabelledStretch]] = {number: [] for number in users}
    for line, text in enumerate((raw_data / LABELS_FILE).read_text(encoding="ascii").splitlines(), start=1):
        stretch = LabelledStretch.from_line(line, text)
        if stretch.experiment not in stretches:
            raise TimeNetConnectorError(f"{LABELS_FILE}:{line}: experiment {stretch.experiment} has no sensor files")
        stretches[stretch.experiment].append(stretch)
    if unlabelled := [number for number, rows in stretches.items() if not rows]:
        raise TimeNetConnectorError(f"{LABELS_FILE}: experiments {unlabelled} have no labels")
    return [Experiment(raw_data, number, user, tuple(stretches[number])) for number, user in users.items()]


class HAPTConnector(BaseConnector[Path]):
    """Connector for the raw recordings of HAPT, version 2.1 of the UCI smartphone activity dataset."""

    async def download_async(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """Download and extract the release archive once.

        Args:
            cache_dir: The directory that holds the extracted files.

        Returns:
            The ``RawData`` folder.
        """
        root = await ensure_archive(ARCHIVE_URL, cache_dir, filename="hapt.zip", sha256=ARCHIVE_SHA256)
        return root / "RawData"

    def convert(self, raw_data: Path) -> TimeFDataset:
        """Create one Record for each experiment, and its tasks.

        Args:
            raw_data: The folder from :meth:`download_async`.

        Returns:
            The populated dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for experiment in read_experiments(raw_data):
            record = dataset.add_record(experiment.create_record())
            dataset.add_tasks(list(experiment.create_tasks(record)))
        return dataset


CONNECTOR = HAPTConnector
