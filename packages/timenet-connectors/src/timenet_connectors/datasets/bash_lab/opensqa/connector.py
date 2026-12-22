"""OpenSQA training questions are linked to the published SensorCaps records."""

from collections.abc import Iterable, Iterator, Mapping
from functools import partial
import hashlib
from pathlib import Path
from typing import Annotated, Literal

import numpy as np
from pydantic import BaseModel, Field, StrictFloat, TypeAdapter, ValidationError

from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import Loading, LoadPlan
from timenet.types import AnswerTask, Split, read_value
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.bash_lab.opensqa.parser import parse_pairs
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


class _Part(BaseModel, frozen=True, extra="forbid"):
    path: str
    sha256: str
    rows: int
    tasks: int
    excluded: frozenset[int]
    truncated: frozenset[int]


_USER_SECTIONS = 4
_PARTS = TypeAdapter(dict[str, _Part]).validate_json(Path(__file__).with_name("release.json").read_bytes())
_SAMPLES = TypeAdapter(
    Annotated[list[tuple[StrictFloat, StrictFloat, StrictFloat]], Field(min_length=60, max_length=60)]
)


class _Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class _Row(DataRow):
    messages: tuple[_Message, _Message, _Message]

    def verify_window(self, record: Record, location: str) -> None:
        """Both arrays are compared at the precision stored by SensorCaps.

        Raises:
            TimeNetConnectorError: If the messages or samples disagree with the release.
        """
        system, user, assistant = self.messages
        if (system.role, user.role, assistant.role) != ("system", "user", "assistant"):
            raise TimeNetConnectorError(f"{location}: expected system, user and assistant messages")
        lines = user.content.split("\n", _USER_SECTIONS - 1)
        if (
            len(lines) != _USER_SECTIONS
            or not lines[1].startswith("Gyroscope:")
            or not lines[2].startswith("Accelerometer:")
        ):
            raise TimeNetConnectorError(f"{location}: missing sensor arrays")
        try:
            gyro = _SAMPLES.validate_json(lines[1].removeprefix("Gyroscope:"))
            accel = _SAMPLES.validate_json(lines[2].removeprefix("Accelerometer:"))
        except ValidationError as exc:
            raise TimeNetConnectorError(f"{location}: invalid sensor readings: {exc}") from exc
        # The published array order is preserved by SensorCaps even for the corrected PAMAP2 names.
        expected = np.column_stack((accel, gyro)).astype(np.float32)
        actual = np.column_stack([signal.to_numpy() for signal in record.signals])
        if not np.array_equal(expected, actual):
            raise TimeNetConnectorError(f"{location}: sensor values differ from SensorCaps record {record.id}")


def _windows(records: Iterable[Record]) -> dict[tuple[str, int], Record]:
    windows: dict[tuple[str, int], Record] = {}
    for record in records:
        fields = {a.key: read_value(a.value) for a in record.annotations}
        corpus = fields.get("source_dataset")
        index = fields.get("source_row")
        if not isinstance(corpus, str) or not isinstance(index, int):
            raise TimeNetConnectorError(f"SensorCaps record {record.id}: missing corpus or source row")
        key = (corpus, index)
        if key in windows:
            raise TimeNetConnectorError(f"Duplicate SensorCaps window for {corpus} row {index + 1}")
        windows[key] = record
    return windows


def _tasks(files: Mapping[str, Path], windows: Mapping[tuple[str, int], Record]) -> Iterator[AnswerTask]:
    for name, part in _PARTS.items():
        path = files[name]
        corpus, version = name.rsplit("_", 1)
        count = 0
        number = 0
        for number, row in enumerate(JsonlDataReader(path, _Row).iter_rows(), start=1):
            location = f"{path}:{number}"
            record = windows.get((corpus, number - 1))
            if record is None:
                raise TimeNetConnectorError(f"{location}: no matching SensorCaps window")
            row.verify_window(record, location)
            if number in part.excluded:
                continue
            pairs = parse_pairs(
                row.messages[2].content,
                maximum=10 if version == "v1" else 5,
                location=location,
                truncated=number in part.truncated,
            )
            for pair in pairs:
                if pair.refers_to_context or pair.answer.startswith("Hint:"):
                    continue
                yield AnswerTask(
                    inputs=(record,),
                    prompt=pair.question,
                    targets=pair.answer,
                    split=Split.TRAIN,
                    metadata={
                        "corpus": corpus,
                        "source_version": version,
                        "source_row": number - 1,
                        "qa_index": pair.position,
                    },
                )
                count += 1
        if number != part.rows or count != part.tasks:
            raise TimeNetConnectorError(
                f"{path}: expected {part.rows} rows and {part.tasks} tasks, found {number} and {count}"
            )


class OpenSqaConnector(
    BaseHuggingFaceConnector,
    hf_repo="BASH-Lab/OpenSQA",
    source_revision="ed16a14854a531ba9e71a6786e92a8f427b06b95",
    source_files={name: part.path for name, part in _PARTS.items()},
):
    """Only records are inherited. Answers are streamed from the pinned OpenSQA files."""

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """The file hashes are checked before any row exclusions are applied.

        Returns:
            The inherited windows and the training questions.

        Raises:
            TimeNetConnectorError: If the files or parent windows differ from the pinned release.
        """
        if files.keys() != _PARTS.keys():
            raise TimeNetConnectorError(f"Unexpected OpenSQA partitions: {sorted(files)}")
        for name, path in files.items():
            try:
                with path.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
            except OSError as exc:
                raise TimeNetConnectorError(f"{path}: cannot read OpenSQA source: {exc}") from exc
            if digest != _PARTS[name].sha256:
                raise TimeNetConnectorError(f"{path}: OpenSQA checksum mismatch")
        parent = context.parents[ParentAlias("sensorcaps")]
        dataset = TimeFDataset(metadata=self.metadata())
        # The samples are loaded in bulk for comparison. Their storage remains in the parent.
        imported = dataset.import_from(parent, records=parent.record_ids(), load=LoadPlan(signal_values=Loading.EAGER))
        windows = _windows(imported.records.values())
        expected = sum(part.rows for name, part in _PARTS.items() if name.endswith("_v2"))
        if len(windows) != expected:
            raise TimeNetConnectorError(f"Expected {expected} SensorCaps windows, found {len(windows)}")
        dataset.set_task_stream([AnswerTask], partial(_tasks, files, windows))
        return dataset


CONNECTOR = OpenSqaConnector
