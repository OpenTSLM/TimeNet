"""OpenSQA training questions are linked to the published SensorCaps records."""

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from functools import partial
import hashlib
import logging
from pathlib import Path
from typing import Annotated, Literal, NamedTuple

import numpy as np
import pyarrow.compute as pc
from pydantic import BaseModel, Field, StrictFloat, TypeAdapter, ValidationError

from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import Loading, LoadPlan
from timenet.types import AnswerTask, ObjectKind, Split, read_value
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.bash_lab.opensqa.parser import parse_pairs
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


_LOGGER = logging.getLogger(__name__)


class _Part(BaseModel, frozen=True, extra="forbid"):
    path: str
    sha256: str
    rows: int
    tasks: int
    excluded: frozenset[int]
    truncated: frozenset[int]


_USER_SECTIONS = 4
_PARTS = TypeAdapter(dict[str, _Part]).validate_json(Path(__file__).with_name("release.json").read_bytes())
PAMAP2_FILES = {"pamap2_v2": _PARTS["pamap2_v2"].path}
_SAMPLES = TypeAdapter(
    Annotated[list[tuple[StrictFloat, StrictFloat, StrictFloat]], Field(min_length=60, max_length=60)]
)


@dataclass(frozen=True, slots=True, kw_only=True)
class _WindowKey:
    """A recording is identified by its corpus and zero-based row in the source file."""

    corpus: str
    source_row: int


class _Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class _Messages(NamedTuple):
    system: _Message
    user: _Message
    assistant: _Message


class _Row(DataRow):
    messages: _Messages

    def verify_window(self, record: Record, location: str) -> None:
        """Both arrays are compared at the precision stored by SensorCaps.

        Raises:
            TimeNetConnectorError: If the messages or samples disagree with the release.
        """
        messages = self.messages
        if (messages.system.role, messages.user.role, messages.assistant.role) != ("system", "user", "assistant"):
            raise TimeNetConnectorError(f"{location}: expected system, user and assistant messages")
        lines = messages.user.content.split("\n", _USER_SECTIONS - 1)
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


def _windows(records: Iterable[Record]) -> dict[_WindowKey, Record]:
    windows: dict[_WindowKey, Record] = {}
    for record in records:
        fields = {a.key: read_value(a.value) for a in record.annotations}
        corpus = fields.get("source_dataset")
        index = fields.get("source_row")
        if not isinstance(corpus, str) or not isinstance(index, int):
            raise TimeNetConnectorError(f"SensorCaps record {record.id}: missing corpus or source row")
        key = _WindowKey(corpus=corpus, source_row=index)
        if key in windows:
            raise TimeNetConnectorError(f"Duplicate SensorCaps window for {corpus} row {index + 1}")
        windows[key] = record
    return windows


def _tasks(files: Mapping[str, Path], windows: Mapping[_WindowKey, Record]) -> Iterator[AnswerTask]:
    for name, path in files.items():
        part = _PARTS[name]
        corpus, version = name.rsplit("_", 1)
        count = 0
        number = 0
        for number, row in enumerate(JsonlDataReader(path, _Row).iter_rows(), start=1):
            location = f"{path}:{number}"
            key = _WindowKey(corpus=corpus, source_row=number - 1)
            record = windows.get(key)
            if record is None:
                raise TimeNetConnectorError(f"{location}: no matching SensorCaps window")
            row.verify_window(record, location)
            if number in part.excluded:
                continue
            pairs = parse_pairs(
                row.messages.assistant.content,
                maximum=10 if version == "v1" else 5,
                location=location,
                truncated=number in part.truncated,
            )
            for pair in pairs:
                if pair.refers_to_context or pair.answer.startswith("Hint:"):
                    continue
                if version == "v2" and pair.refers_to_miscomputed_feature:
                    continue
                yield AnswerTask(
                    inputs=(record,),
                    prompt=pair.question,
                    targets=pair.answer,
                    split=Split.TRAIN,
                    metadata={
                        "corpus": key.corpus,
                        "source_version": version,
                        "source_row": key.source_row,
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
    source_files={name: part.path for name, part in _PARTS.items() if name not in PAMAP2_FILES},
):
    """Only records are inherited. Answers are streamed from the pinned OpenSQA files."""

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """The file hashes are checked before any row exclusions are applied.

        Returns:
            The inherited windows and the training questions.

        Raises:
            TimeNetConnectorError: If the files or parent windows differ from the pinned release.
        """
        _LOGGER.warning(
            "OpenSQA was withdrawn from the TimeNet registries. Avoid training or evaluation with these tasks. "
            "Generated answers can attribute readings to the wrong axis or invent events."
        )
        if files.keys() != self.SOURCE_FILES.keys():
            raise TimeNetConnectorError(f"Unexpected OpenSQA partitions: {sorted(files)}")
        # Stable task IDs are assigned in manifest order, regardless of download order.
        files = {name: files[name] for name in self.SOURCE_FILES}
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
        # Each SensorCaps partition is named after its v2 file. Only selected records are inherited.
        annotations = parent.read_annotation_table(ObjectKind.RECORD)
        selected = annotations.filter(
            (pc.field("key") == "source_partition") & pc.field("text_value").isin(list(files))
        )
        imported = dataset.import_from(
            parent, records=selected["object_id"].to_pylist(), load=LoadPlan(signal_values=Loading.EAGER)
        )
        windows = _windows(imported.records.values())
        expected = sum(_PARTS[name].rows for name in files if name.endswith("_v2"))
        if len(windows) != expected:
            raise TimeNetConnectorError(f"Expected {expected} SensorCaps windows, found {len(windows)}")
        dataset.set_task_stream([AnswerTask], partial(_tasks, files, windows))
        return dataset


CONNECTOR = OpenSqaConnector
