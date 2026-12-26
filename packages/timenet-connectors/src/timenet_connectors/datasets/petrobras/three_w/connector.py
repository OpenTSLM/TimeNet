"""The 3W connector: recordings of offshore oil wells, labelled by experts with rare undesirable events.

Each source file is one instance: a recording of a real well, a simulation, or a curve that experts drew
by hand. Each instance becomes one Record with a Signal for each process variable that has values.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from functools import partial
from pathlib import Path
from typing import Self

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    Annotation,
    ClassificationTask,
    LocalizationMode,
    Split,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
)
from timenet_connectors.datasets.petrobras.three_w.labels import (
    EVENT_BY_CODE,
    EVENT_TYPE,
    WELL_STATUS_BY_CODE,
    Event,
    LabelRun,
    Phase,
    find_label_runs,
)
from timenet_connectors.datasets.petrobras.three_w.variables import VARIABLES, Variable
from timenet_connectors.download import ensure_archive


ARCHIVE_URL = "https://ndownloader.figshare.com/files/55019255"
"""3W 2.0.0 on Figshare, DOI 10.6084/m9.figshare.29205836.v1."""
ARCHIVE_SHA256 = "c037a6a9d5dcc9b2add7b9ea413f5cff367c57bad3a93faac1d1d32da27fcbea"

VALIDATION_WELLS = frozenset(f"WELL-{number:05d}" for number in (3, 7, 16, 21, 27, 30, 41))
TEST_WELLS = frozenset(f"WELL-{number:05d}" for number in (1, 4, 12, 13, 15, 22, 29, 31, 37, 40))
"""The wells of a split are fixed by hand, so that the test split has real instances of every event type.
Four event types were recorded in only two or three wells, and random splits by well often miss them."""

SAMPLED_AT_1_HZ = RegularAxis.from_rate_hz(1)
_ONE_SECOND = np.timedelta64(1, "s")

CLASSIFICATION_PROMPT = "Which event does this recording of an offshore oil well show?"
LOCALIZATION_PROMPT = (
    "This recording of an offshore oil well shows an undesirable event. When is its transient phase, "
    "which is the change from normal operation to the steady phase of the event?"
)


class Provenance(StrEnum):
    """Where an instance comes from."""

    REAL = "real"
    SIMULATED = "simulated"
    DRAWN = "drawn"


_PROVENANCE_BY_PREFIX = {"WELL": Provenance.REAL, "SIMULATED": Provenance.SIMULATED, "DRAWN": Provenance.DRAWN}


@dataclass(frozen=True)
class InstanceFile:
    """One Parquet file of the release, such as ``2/WELL-00013_20170329010229.parquet``."""

    path: Path
    event: Event
    """The event type of the folder that holds the file."""
    provenance: Provenance
    well: str | None
    """The well of a real instance."""

    @classmethod
    def from_path(cls, path: Path) -> Self:
        """Read the event type, provenance and well from the path of a file.

        Returns:
            The file.

        Raises:
            TimeNetConnectorError: If the file name has an unknown prefix.
        """
        source = path.stem.split("_")[0]
        provenance = _PROVENANCE_BY_PREFIX.get(source.split("-")[0])
        if provenance is None:
            raise TimeNetConnectorError(f"{path}: unknown kind of instance {source!r}")
        return cls(
            path=path,
            event=EVENT_BY_CODE[int(path.parent.name)],
            provenance=provenance,
            well=source if provenance is Provenance.REAL else None,
        )

    @property
    def name(self) -> str:
        """The folder and the file name. File names alone repeat across folders."""
        return f"{self.path.parent.name}/{self.path.stem}"

    @property
    def split(self) -> Split:
        """The split of the well. Simulations are for training, because many of them are nearly identical."""
        if self.well in VALIDATION_WELLS:
            return Split.VALIDATION
        if self.well in TEST_WELLS:
            return Split.TEST
        return Split.TRAIN

    def read_instance(self) -> "Instance":
        """Read the labels and the size of the instance, but not the values of its variables.

        Returns:
            The instance.

        Raises:
            TimeNetConnectorError: If the timestamps are not one second apart, or a label is unknown.
        """
        table = pq.read_table(self.path, columns=["timestamp", "class", "state"]).combine_chunks()
        timestamps = table["timestamp"].to_numpy()
        if (np.diff(timestamps) != _ONE_SECOND).any():
            raise TimeNetConnectorError(f"{self.name}: the timestamps are not one second apart")
        status_runs = find_label_runs(table["state"].chunk(0))
        if unknown := {run.code for run in status_runs} - WELL_STATUS_BY_CODE.keys():
            raise TimeNetConnectorError(f"{self.name}: unknown well status {sorted(unknown)}")
        return Instance(
            file=self,
            start=np.datetime_as_string(timestamps[0], unit="s"),
            n_seconds=len(table),
            class_runs=tuple(find_label_runs(table["class"].chunk(0))),
            status_runs=tuple(status_runs),
        )

    def read_variable(self, variable: Variable) -> pa.Array:
        """Read all values of one variable, with nulls where the release has none.

        Returns:
            One value for each second.
        """
        return pq.read_table(self.path, columns=[variable.name])[variable.name].combine_chunks()


@dataclass(frozen=True)
class Instance:
    """One instance of 3W with its expert labels."""

    file: InstanceFile
    start: str
    """The first timestamp. The release states no time zone."""
    n_seconds: int
    class_runs: tuple[LabelRun, ...]
    status_runs: tuple[LabelRun, ...]

    def create_record(self) -> Record:
        """Create the Record of the instance, with the expert labels as annotations.

        Returns:
            The Record, not yet added to a dataset.
        """
        return Record(
            sources=[Source("Well", signals=self._create_signals())],
            time_span=TimeInterval.seconds(0, self.n_seconds),
            metadata={"instance": self.file.name, "start": self.start},
            annotations=[*self._describe_origin(), *self._describe_phases(), *self._describe_well_status()],
        )

    def create_tasks(self, record: Record) -> Iterator[Task]:
        """Create the tasks of the instance from the annotations of its Record.

        Some instances are filed under an event, but none of their seconds has the label of the event.
        They get no task, because the event cannot be found in the recording.

        Yields:
            The classification of the event, then the localization of its transient phase, if it has one.
        """
        phases = {self.file.event.phase_of(run.code) for run in self.class_runs}
        if self.file.event.code != 0 and phases <= {Phase.NORMAL}:
            return
        sensor_descriptions = [annotation for signal in record.walk_signals() for annotation in signal.annotations]
        yield ClassificationTask(
            inputs=[record],
            prompt=CLASSIFICATION_PROMPT,
            input_annotations=sensor_descriptions,
            targets=self.file.event.label.name,
            label_set=EVENT_TYPE,
            split=self.file.split,
        )
        if Phase.TRANSIENT in phases:
            yield TemporalLocalizationTask(
                inputs=[record],
                prompt=LOCALIZATION_PROMPT,
                input_annotations=sensor_descriptions,
                target_annotations=[
                    annotation
                    for annotation in record.annotations
                    if annotation.key == "event_phase" and annotation.value == Phase.TRANSIENT
                ],
                mode=LocalizationMode.EXHAUSTIVE,
                split=self.file.split,
            )

    def _create_signals(self) -> Iterator[Signal]:
        """Create a Signal for each variable that has values. The values are read when they are needed."""
        file_metadata = pq.read_metadata(self.file.path)
        column_numbers = {name: number for number, name in enumerate(file_metadata.schema.names)}
        for variable in VARIABLES:
            n_missing = sum(
                file_metadata.row_group(group).column(column_numbers[variable.name]).statistics.null_count
                for group in range(file_metadata.num_row_groups)
            )
            if n_missing == self.n_seconds:
                continue
            yield Signal.from_loader(
                spec=variable.spec,
                time_axis=SAMPLED_AT_1_HZ,
                name=variable.name,
                loader=partial(self.file.read_variable, variable),
                n_values=self.n_seconds,
                null_count=n_missing,
                annotations=[Annotation("description", value=variable.description)],
            )

    def _describe_origin(self) -> Iterator[Annotation]:
        yield Annotation("provenance", value=self.file.provenance)
        yield Annotation("event_type", value=self.file.event.label.name)
        if self.file.well is not None:
            yield Annotation("well", value=self.file.well)

    def _describe_phases(self) -> Iterator[Annotation]:
        for run in self.class_runs:
            yield Annotation("event_phase", value=self.file.event.phase_of(run.code), span=run.span)

    def _describe_well_status(self) -> Iterator[Annotation]:
        for run in self.status_runs:
            yield Annotation("well_status", value=WELL_STATUS_BY_CODE[run.code], span=run.span)


class ThreeWConnector(BaseConnector[list[InstanceFile]]):
    """Connector for version 2.0.0 of the 3W dataset."""

    async def download_async(self, cache_dir: Path) -> list[InstanceFile]:  # ruff: ignore[no-self-use]
        """Download and extract the release archive once.

        Args:
            cache_dir: The directory that holds the extracted files.

        Returns:
            Every instance file of the release, sorted by path.
        """
        root = await ensure_archive(ARCHIVE_URL, cache_dir, filename="3w.zip", sha256=ARCHIVE_SHA256)
        return [InstanceFile.from_path(path) for path in sorted(root.glob("[0-9]/*.parquet"))]

    def convert(self, files: list[InstanceFile]) -> TimeFDataset:
        """Create one Record for each instance, and its tasks.

        Hand-drawn instances are left out, because their pressures are not in the unit that the release
        states, and the release does not say which unit they have.

        Args:
            files: The instance files from :meth:`download_async`.

        Returns:
            The populated dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for file in files:
            if file.provenance is Provenance.DRAWN:
                continue
            instance = file.read_instance()
            record = dataset.add_record(instance.create_record())
            dataset.add_tasks(list(instance.create_tasks(record)))
        return dataset


CONNECTOR = ThreeWConnector
