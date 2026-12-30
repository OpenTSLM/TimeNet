"""Preserve SensorCaps windows and their source text independently of training tasks."""

from collections.abc import Mapping
from dataclasses import dataclass
from functools import lru_cache, partial
from pathlib import Path
import re
from typing import Annotated, ClassVar, Literal

import pyarrow as pa
from pydantic import BaseModel, ConfigDict, Field, FiniteFloat, Strict, TypeAdapter, ValidationError

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, LazyText, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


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
_FEATURE_KEYS = {
    f"{sensor} {feature}": f"{sensor.lower()}_{feature.lower().replace(' ', '_')}"
    for sensor in ("Gyroscope", "Accelerometer")
    for feature in ("moving average", "FFT", "minimum", "maximum", "median", "variance")
}
_HEADING = re.compile(r"^([^:\n]+):", re.MULTILINE)

_XYZValues = Annotated[list[Annotated[FiniteFloat, Strict()]], Field(min_length=3, max_length=3)]
_SENSOR_VALUES = TypeAdapter(Annotated[list[_XYZValues], Field(min_length=1)])


class _Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: Annotated[str, Field(pattern=r"\S")]


class _SourceRow(DataRow):
    """The three messages of a SensorCaps example."""

    model_config = ConfigDict(extra="ignore")
    messages: tuple[_Message, _Message, _Message]


@dataclass(frozen=True, slots=True)
class _UserMessage:
    summary: str
    location: str | None
    accelerometer: list[list[float]]
    gyroscope: list[list[float]]
    features: Mapping[str, str]


def _sections(text: str) -> dict[str, str]:
    # The FFT and moving averages wrap across many lines. They can contain complex
    # numbers and NumPy ellipses, so retain the text between consecutive headings.
    pieces = _HEADING.split(text)
    if pieces[0].strip():
        raise TimeNetConnectorError("unexpected text before the first section")
    fields: dict[str, str] = {}
    for heading, value in zip(pieces[1::2], pieces[2::2], strict=True):
        if heading in fields:
            raise TimeNetConnectorError(f"repeated {heading} section")
        if not value.strip():
            raise TimeNetConnectorError(f"empty {heading} section")
        fields[heading] = value.strip()
    expected = {"Summary", "Accelerometer", "Gyroscope", *_FEATURE_KEYS}
    if fields.keys() - {"Location"} != expected:
        raise TimeNetConnectorError(
            f"unexpected or missing sections: {sorted(expected ^ (fields.keys() - {'Location'}))}"
        )
    return fields


def _parse_user(text: str) -> _UserMessage:
    fields = _sections(text)
    acc = _SENSOR_VALUES.validate_json(fields["Accelerometer"])
    gyro = _SENSOR_VALUES.validate_json(fields["Gyroscope"])
    if len(acc) != len(gyro):
        raise TimeNetConnectorError("Accelerometer and Gyroscope lengths differ")
    if len(acc) != _EXPORTED_SAMPLES:
        raise TimeNetConnectorError(f"expected {_EXPORTED_SAMPLES} readings per sensor in the pinned v2 release")
    return _UserMessage(
        summary=fields["Summary"],
        location=fields.get("Location"),
        accelerometer=acc,
        gyroscope=gyro,
        features={key: fields[heading] for heading, key in _FEATURE_KEYS.items()},
    )


def _read_features(path: Path, offset: int) -> Mapping[str, str]:
    try:
        with path.open("rb") as stream:
            stream.seek(offset)
            row = _SourceRow.model_validate_json(stream.readline())
        fields = _sections(row.messages[1].content)
        return {key: fields[heading] for heading, key in _FEATURE_KEYS.items()}
    except (OSError, ValidationError, TimeNetConnectorError) as exc:
        raise TimeNetConnectorError(f"{path} at byte {offset}: {exc}") from exc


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
    """Build the SensorCaps corpus with the original captions as record annotations."""

    SOURCE_ROWS: ClassVar[Mapping[str, int]] = _SOURCE_ROWS

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Convert each published row into one six-channel record.

        Args:
            files: The JSONL file of each partition.

        Returns:
            Sensor windows with text loaded from the pinned files during writing.

        Raises:
            TimeNetConnectorError: If source rows violate the SensorCaps mapping.
        """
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
        # Keep only the last row while packing its 12 features. Each conversion
        # gets its own cache so a later build cannot reuse an earlier file.
        read_features = lru_cache(maxsize=1)(_read_features)

        def feature(path: Path, offset: int, key: str) -> str:
            return read_features(path, offset)[key]

        for part, path in files.items():
            count = 0
            reader = JsonlDataReader(path, _SourceRow)
            for index, item in enumerate(reader.iter_rows_with_offsets()):
                system, user, caption = item.row.messages
                try:
                    if (system.role, user.role, caption.role) != ("system", "user", "assistant"):
                        raise TimeNetConnectorError("expected system, user and assistant messages in order")
                    parsed = _parse_user(user.content)
                except (TimeNetConnectorError, ValidationError) as exc:
                    raise TimeNetConnectorError(f"{path} ({part}, row {index}): {exc}") from exc
                annotations = [
                    Annotation("source_dataset", value=part.removesuffix("_v2")),
                    Annotation("source_partition", value=part),
                    Annotation("source_file", value=self.SOURCE_FILES[part]),
                    Annotation("source_row", value=index),
                    Annotation("activity_summary", value=parsed.summary),
                    Annotation("source_instruction", value=system.content),
                    Annotation("source_caption", value=caption.content),
                ]
                if parsed.location is not None:
                    annotations.append(Annotation("sensor_location", value=parsed.location))
                for key, text in parsed.features.items():
                    value = LazyText(partial(feature, path, item.offset, key), length=len(text))
                    annotations.append(Annotation(key, value=value))
                dataset.add_record(Record(sources=[_imu(part, parsed)], annotations=annotations))
                count += 1
            expected = self.SOURCE_ROWS[part]
            if count != expected:
                raise TimeNetConnectorError(f"{path} ({part}): expected {expected} rows, found {count}")
        return dataset


def _imu(part: str, user: _UserMessage) -> Source:
    channels = _PAMAP2_CHANNELS if part == "pamap2_v2" else _CHANNELS
    arrays = (user.accelerometer, user.gyroscope)
    signals = [
        Signal.from_irregular(
            pa.array((sample[dimension] for sample in arrays[sensor]), type=pa.float32()),
            name=name,
            spec=spec,
            time_offsets_us=_TIME_OFFSETS_US.to_numpy(),
        )
        for spec, name, sensor, dimension in channels
    ]
    return Source("IMU", signals=signals)


CONNECTOR = SensorCapsConnector
