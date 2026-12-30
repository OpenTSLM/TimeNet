"""Convert pinned SensorCaps chat rows into IMU Signals and streamed caption tasks.

The connector reads the original pinned JSONL files with the shared source reader. Signal values
are materialized during conversion; task text is streamed from the source files when needed.
"""

from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from functools import partial
import logging
from pathlib import Path
from typing import Annotated, ClassVar

import pyarrow as pa
from pydantic import ConfigDict, Field, FiniteFloat, JsonValue, Strict, TypeAdapter, ValidationError

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.errors import TimeFValidationError
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


_LOGGER = logging.getLogger(__name__)


DECLARED_SAMPLING_RATE_HZ = 10
_SOURCE_SAMPLING_RATE_HZ = 20
_SOURCE_WINDOW_SAMPLES = 120
_EXPORTED_SAMPLES = 60
# Apply the shared SensorCaps timing interpretation to all five partitions: upstream selects
# round(linspace(0, 119, 60)) from a 20 Hz window. These are
# reconstructed relative offsets, not acquisition timestamps or a regular 10 Hz cadence.
# https://github.com/BASHLab/LLaSA/blob/main/llasa_v2_data_generation.py
_TIME_OFFSETS_US = pa.array(
    [
        round(index * (_SOURCE_WINDOW_SAMPLES - 1) / (_EXPORTED_SAMPLES - 1)) * (1_000_000 // _SOURCE_SAMPLING_RATE_HZ)
        for index in range(_EXPORTED_SAMPLES)
    ],
    type=pa.int64(),
)
_SPECS = (
    # Upstream rounds IMU values to six decimal places. Use compact float32 storage, accepting
    # normal binary floating-point rounding rather than implying exact decimal preservation.
    TimeSeriesSpec(spec_type="accelerometer", name="Accelerometer", unit_value=None, dtype="float32"),
    TimeSeriesSpec(spec_type="gyroscope", name="Gyroscope", unit_value=None, dtype="float32"),
)
_AXES = ("x", "y", "z")
_CHANNELS = tuple(
    (spec, f"{spec.spec_type}_{axis}", sensor, dimension)
    for sensor, spec in enumerate(_SPECS)
    for dimension, axis in enumerate(_AXES)
)
# The published PAMAP2 arrays are shifted by one raw column relative to XYZ groups.
# Verified against all 9,672 examples and UCI's per-IMU column layout:
# https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring
# Keep the published values/order, but identify their actual physical channels.
_PAMAP2_CHANNELS = (
    (_SPECS[0], "accelerometer_16g_y", 0, 0),
    (_SPECS[0], "accelerometer_16g_z", 0, 1),
    (_SPECS[0], "accelerometer_6g_x", 0, 2),
    (_SPECS[1], "gyroscope_y", 1, 0),
    (_SPECS[1], "gyroscope_z", 1, 1),
    (
        TimeSeriesSpec(spec_type="magnetometer", name="Magnetometer", unit_value=None, dtype="float32"),
        "magnetometer_x",
        1,
        2,
    ),
)
_ROLES = ("system", "user", "assistant")
_XYZValues = Annotated[list[Annotated[FiniteFloat, Strict()]], Field(min_length=3, max_length=3)]
_SENSOR_VALUES = TypeAdapter(Annotated[list[_XYZValues], Field(min_length=1)])


class _SourceRow(DataRow):
    """Published JSONL messages before SensorCaps-specific parsing."""

    model_config = ConfigDict(extra="ignore")

    messages: JsonValue


@dataclass(frozen=True)
class _RowRef:
    part: str
    path: Path
    index: int

    @property
    def key(self) -> tuple[str, int]:
        return self.part, self.index

    @property
    def context(self) -> str:
        return f"{self.path} ({self.part}, row {self.index})"


@dataclass(frozen=True)
class _ParsedRow:
    system: str
    caption: str
    summary: str
    location: str | None
    features: str
    values: tuple[list[list[float]], list[list[float]]]


def _sensor_values(text: str, name: str) -> list[list[float]]:
    """Decode and validate one time-major numeric xyz array.

    Returns:
        Validated numeric triples in source order.

    Raises:
        TimeFValidationError: If the decoded values are empty, ragged, or nonnumeric.
    """
    try:
        # Finite published values do not imply complete raw measurements: PAMAP2's
        # missing readings appear to have been zero-filled before upstream resampling.
        return _SENSOR_VALUES.validate_json(text)
    except ValidationError as exc:
        raise TimeFValidationError(f"{name}: {exc}") from exc


def _user_sections(user: str) -> tuple[dict[str, str], str]:
    """Separate structured fields from verbatim multiline feature text.

    Returns:
        Named source fields and the remaining original feature text.

    Raises:
        TimeFValidationError: If a structured field is repeated.
    """
    sections: dict[str, str] = {}
    feature_lines: list[str] = []
    for line in user.splitlines(keepends=True):
        heading, separator, value = line.partition(":")
        if separator and heading in {"Summary", "Accelerometer", "Gyroscope", "Location"}:
            if heading in sections:
                raise TimeFValidationError(f"repeated {heading} section")
            sections[heading] = value.strip()
        else:
            # NumPy statistics can span lines and contain complex numbers or ellipses.
            # Preserve their original text, including headings and whitespace.
            feature_lines.append(line)
    return sections, "".join(feature_lines)


def _message_contents(row: JsonValue) -> tuple[str, str, str]:
    """Validate and extract the ordered system, user, and assistant messages.

    Returns:
        The three nonempty message contents in source order.

    Raises:
        TimeFValidationError: If messages are missing, empty, or out of order.
    """
    messages = row.get("messages") if isinstance(row, dict) else None
    if not isinstance(messages, list) or len(messages) != len(_ROLES):
        raise TimeFValidationError("expected system, user, and assistant messages")
    contents: list[str] = []
    for message, role in zip(messages, _ROLES, strict=True):
        content = message.get("content") if isinstance(message, dict) else None
        if (
            not isinstance(message, dict)
            or message.get("role") != role
            or not isinstance(content, str)
            or not content.strip()
        ):
            raise TimeFValidationError(f"expected a nonempty {role} message")
        contents.append(content)
    return contents[0], contents[1], contents[2]


def _section_values(sections: dict[str, str]) -> tuple[list[list[float]], list[list[float]]]:
    """Validate structured fields and decode the paired sensor arrays.

    Returns:
        Accelerometer and gyroscope readings in source order.

    Raises:
        TimeFValidationError: If fields are missing or invalid for the pinned release.
    """
    if not sections.get("Summary"):
        raise TimeFValidationError("missing or empty Summary section")
    for heading in ("Accelerometer", "Gyroscope"):
        if heading not in sections:
            raise TimeFValidationError(f"missing {heading} section")
    accelerometer = _sensor_values(sections["Accelerometer"], "Accelerometer")
    gyroscope = _sensor_values(sections["Gyroscope"], "Gyroscope")
    if len(accelerometer) != len(gyroscope):
        raise TimeFValidationError("Accelerometer and Gyroscope lengths differ")
    if len(accelerometer) != _EXPORTED_SAMPLES:
        raise TimeFValidationError(f"expected {_EXPORTED_SAMPLES} readings per sensor in the pinned v2 release")
    if "Location" in sections and not sections["Location"]:
        raise TimeFValidationError("empty Location section")
    return accelerometer, gyroscope


def _parse_row(row: _SourceRow, context: str) -> _ParsedRow:
    """Parse a source row, adding file and row context to decoding failures.

    Returns:
        Captioning instructions, targets, descriptive fields, and validated sensor arrays.

    Raises:
        TimeFValidationError: If the JSON, messages, or sensor sections are malformed.
    """
    try:
        system, user, caption = _message_contents(row.model_dump())
        sections, features = _user_sections(user)
        values = _section_values(sections)
        return _ParsedRow(
            system,
            caption,
            sections["Summary"],
            sections.get("Location"),
            features,
            values,
        )
    except (ValueError, UnicodeError, OverflowError, RecursionError) as exc:
        # Source text is untrusted; retain the narrow decoding failure and identify its exact row.
        raise TimeFValidationError(f"{context}: {exc}") from exc


def _iter_rows(part: str, path: Path) -> Iterator[tuple[_RowRef, _ParsedRow]]:
    """Read a JSONL file one row at a time.

    Yields:
        Each row reference and its decoded contents.
    """
    for index, row in enumerate(JsonlDataReader(path, _SourceRow).iter_rows()):
        ref = _RowRef(part, path, index)
        yield ref, _parse_row(row, ref.context)


def _iter_tasks(files: Mapping[str, Path], records: Mapping[tuple[str, int], Record]) -> Iterator[AnswerTask]:
    """Re-read original system prompts and caption targets without retaining the corpus.

    Yields:
        A caption task with its instruction prompt and registered input Record.
    """
    for part, path in files.items():
        for ref, row in _iter_rows(part, path):
            record = records[ref.key]
            context = [
                annotation
                for annotation in record.annotations
                if annotation.key in {"activity_summary", "sensor_location"}
            ]
            yield AnswerTask(
                inputs=(record,),
                targets=row.caption,
                prompt=f"{row.system}\n\n{row.features}" if row.features.strip() else row.system,
                input_annotations=context,
                split=Split.TRAIN,
            )


# Pinned inventory of the original captioning files.
_SOURCE_ROWS = {
    "hhar_v2": 9166,
    "motion_v2": 4534,
    "pamap2_v2": 9672,
    "shoaib_v2": 10500,
    "uci_v2": 2088,
}


class SensorCapsConnector(
    BaseHuggingFaceConnector,
    hf_repo="BASH-Lab/SensorCaps",
    source_revision="4242e07feaacb0ee3aff86182a62914fa7abacef",
    source_files={partition: f"data/{partition}-00000-of-00001.jsonl" for partition in _SOURCE_ROWS},
):
    """Build SensorCaps with in-memory signals and streamed captions."""

    SOURCE_ROWS: ClassVar[Mapping[str, int]] = _SOURCE_ROWS

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Index local rows into six-channel Records and a re-iterable caption stream.

        Args:
            files: The JSONL file of each partition.

        Returns:
            A dataset with materialized signals and streamed caption tasks.

        Raises:
            TimeFValidationError: If source rows violate the SensorCaps mapping.
        """
        _LOGGER.warning(
            "SensorCaps was withdrawn from the TimeNet registries. Avoid training or evaluation with these tasks. "
            "Generated captions use misleading statistics and incorrect PAMAP2 channel labels."
        )
        dataset = TimeFDataset(
            metadata=self.metadata(),
            annotations=[
                Annotation("declared_sampling_rate_hz", value=DECLARED_SAMPLING_RATE_HZ),
                Annotation("source_sampling_rate_hz", value=_SOURCE_SAMPLING_RATE_HZ),
                Annotation("source_window_samples", value=_SOURCE_WINDOW_SAMPLES),
                Annotation(
                    "time_axis_reconstruction",
                    value="round(linspace(0, 119, 60)) / 20 seconds relative to window start",
                ),
            ],
        )
        records: dict[tuple[str, int], Record] = {}
        for part, path in files.items():
            count = 0
            for ref, row in _iter_rows(part, path):
                record = self._make_record(ref, row)
                dataset.add_record(record)
                records[ref.key] = record
                count += 1
            # Every pinned count is nonzero, so this also rejects an empty partition.
            expected = self.SOURCE_ROWS[part]
            if count != expected:
                raise TimeFValidationError(f"{path} ({part}): expected {expected} rows, found {count}")
        dataset.set_task_stream([AnswerTask], partial(_iter_tasks, files, records))
        return dataset

    def _make_record(self, ref: _RowRef, row: _ParsedRow) -> Record:
        """Build one six-channel IMU Record with its source provenance.

        Returns:
            A Record with materialized sensor values and annotations from the original row.
        """
        channels = _PAMAP2_CHANNELS if ref.part == "pamap2_v2" else _CHANNELS
        # Retain published values, including upstream zero-filled PAMAP2 gaps.
        signals = [
            Signal.from_irregular(
                pa.array((sample[dimension] for sample in row.values[sensor]), type=pa.float32()),
                name=name,
                spec=spec,
                time_offsets_us=_TIME_OFFSETS_US.to_numpy(),
            )
            for spec, name, sensor, dimension in channels
        ]
        source = ref.part.rsplit("_", 1)[0]
        metadata: dict[str, str | int] = {
            "source_dataset": source,
            "source_partition": ref.part,
            "source_file": self.SOURCE_FILES[ref.part],
            "source_row": ref.index,
            "activity_summary": row.summary,
        }
        if row.location is not None:
            metadata["sensor_location"] = row.location
        return Record(
            sources=[Source("IMU", signals=signals)],
            annotations=[Annotation(key, value=value) for key, value in metadata.items()],
        )


CONNECTOR = SensorCapsConnector
