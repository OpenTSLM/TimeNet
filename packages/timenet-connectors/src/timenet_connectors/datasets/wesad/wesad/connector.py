"""Convert the pinned WESAD archive to one record per subject, at the devices' native sampling rates.

Each record has two Sources, the chest-worn RespiBAN and the wrist-worn Empatica E4, with the
signals of the authors' synchronized pickle. The study protocol conditions are time intervals on
the record.
"""

from dataclasses import dataclass
from functools import partial
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, TimeInterval, TimeOrigin, TimeSeriesSpec, ureg
from timenet_connectors.datasets.wesad.wesad import source_data
from timenet_connectors.datasets.wesad.wesad.source_data import Subject
from timenet_connectors.download import ensure_archive, find_dir_containing


ARCHIVE_URL = "https://uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx/download"
"""The 2.1 GB WESAD archive that the dataset's web page links as the ICMI'18 release."""
_ARCHIVE_FILENAME = "WESAD.zip"

_ACCELERATION = TimeSeriesSpec(
    spec_type="acceleration", name="Acceleration", unit_value=ureg.standard_gravity, dtype="float32"
)
_ECG = TimeSeriesSpec(spec_type="ecg", name="ECG", unit_value=ureg.millivolt, dtype="float32")
_EDA = TimeSeriesSpec(spec_type="eda", name="Electrodermal activity", unit_value=ureg.microsiemens, dtype="float32")
_EMG = TimeSeriesSpec(spec_type="emg", name="EMG", unit_value=ureg.millivolt, dtype="float32")
_RESPIRATION = TimeSeriesSpec(
    spec_type="respiration", name="Respiration (chest expansion)", unit_value=ureg.percent, dtype="float32"
)
_TEMPERATURE = TimeSeriesSpec(spec_type="temperature", name="Skin temperature", unit_value=ureg.degC, dtype="float32")
_BVP = TimeSeriesSpec(spec_type="bvp", name="Blood volume pulse (PPG)", unit_value=ureg.dimensionless, dtype="float32")
_HEART_RATE = TimeSeriesSpec(
    spec_type="heart_rate", name="Heart rate (derived by Empatica)", unit_value=ureg.minute**-1, dtype="float32"
)

# (pickle key, column, signal name, spec) of each signal, per device.
_CHEST = (
    ("ACC", 0, "acc_x", _ACCELERATION),
    ("ACC", 1, "acc_y", _ACCELERATION),
    ("ACC", 2, "acc_z", _ACCELERATION),
    ("ECG", 0, "ecg", _ECG),
    ("EDA", 0, "eda", _EDA),
    ("EMG", 0, "emg", _EMG),
    ("Resp", 0, "resp", _RESPIRATION),
    ("Temp", 0, "temp", _TEMPERATURE),
)
_WRIST = (
    ("ACC", 0, "acc_x", _ACCELERATION),
    ("ACC", 1, "acc_y", _ACCELERATION),
    ("ACC", 2, "acc_z", _ACCELERATION),
    ("BVP", 0, "bvp", _BVP),
    ("EDA", 0, "eda", _EDA),
    ("TEMP", 0, "temp", _TEMPERATURE),
)

_RESPIBAN = "RespiBAN Professional"
_E4 = "Empatica E4"
_HEART_RATE_DESCRIPTION = (
    "The E4's own heart rate from HR.csv, which Empatica derives from the blood volume pulse. The WESAD "
    "readme calls it derived data and recommends the raw signals; it is kept for models that use heart "
    "rate directly."
)
_NOTES_DESCRIPTION = "The authors' notes on this subject's data quality, from the subject's readme."


class _PickleReader:
    """Read signal values from the subjects' pickles for the signals that load lazily.

    It keeps the last pickle it read until a signal of another subject loads, since a pickle holds every
    signal of its subject.
    """

    def __init__(self) -> None:
        self._last: tuple[Path, dict] | None = None

    def read(self, subject: Subject, device: str, key: str, column: int) -> pa.Array:
        """Return one signal of one subject as float32 values in the spec's unit.

        Returns:
            The signal's values as an Arrow array.
        """
        if self._last is None or self._last[0] != subject.pickle_path:
            self._last = None  # release the previous pickle before reading the next
            self._last = (subject.pickle_path, source_data.read_pickle(subject))
        values = np.asarray(self._last[1]["signal"][device][key], dtype=np.float64)[:, column]
        if device == "wrist" and key == "ACC":
            values /= source_data.E4_ACC_UNITS_PER_G
        return pa.array(values.astype(np.float32), type=pa.float32())


@dataclass(frozen=True)
class _Shape:
    """What a record needs from a subject's pickle before its values load."""

    lengths: dict[tuple[str, str], int]
    """The number of samples of each signal, by (device, pickle key)."""
    duration_us: int
    """The end of the latest signal, chest or wrist; the wrist can run up to one sample longer."""
    start_unix_s: float
    conditions: list[tuple[int, int, str]]


def _read_shape(subject: Subject) -> _Shape:
    payload = source_data.read_pickle(subject)
    signals = payload["signal"]
    lengths = {(device, key): len(values) for device in ("chest", "wrist") for key, values in signals[device].items()}
    rates = {("chest", key): source_data.CHEST_RATE_HZ for key in source_data.CHEST_SIGNALS}
    rates |= {("wrist", key): rate for key, rate in source_data.WRIST_RATES_HZ.items()}
    return _Shape(
        lengths=lengths,
        duration_us=max(-(-n * 1_000_000 // rates[signal]) for signal, n in lengths.items()),
        start_unix_s=source_data.recording_start_unix_s(subject, signals["wrist"]["ACC"]),
        conditions=list(source_data.condition_runs(payload["label"])),
    )


def _heart_rate(subject: Subject, start_unix_s: float, duration_us: int) -> Signal:
    """Build the E4's heart rate signal from the samples that start inside the synchronized recording.

    The last kept sample's one-second window can end after the recording; the Record's span covers it.

    Returns:
        The ``hr`` signal, with its ``derived`` annotation.

    Raises:
        TimeNetConnectorError: If ``HR.csv`` is not at 1 Hz or does not overlap the recording.
    """
    hr = source_data.read_e4_csv(subject, "HR.csv")
    if hr.rate_hz != 1:
        raise TimeNetConnectorError(f"{subject.e4_path}: HR.csv has rate {hr.rate_hz} Hz, expected 1 Hz")
    offsets_us = np.round((hr.start_unix_s - start_unix_s + np.arange(len(hr.values))) * 1_000_000).astype(np.int64)
    keep = np.flatnonzero((offsets_us >= 0) & (offsets_us < duration_us))
    if keep.size == 0:
        raise TimeNetConnectorError(f"{subject.e4_path}: HR.csv does not overlap the synchronized recording")
    signal = Signal.from_values(
        hr.values[keep, 0].astype(np.float32),
        spec=_HEART_RATE,
        name="hr",
        time_axis=RegularAxis.from_rate_hz(1, offset_us=int(offsets_us[keep[0]])),
    )
    # from_values takes no annotations, so the signal exists before its annotation does.
    signal.annotate(Annotation("derived", value=True, description=_HEART_RATE_DESCRIPTION))
    return signal


def _build_record(subject: Subject, reader: _PickleReader) -> Record:
    shape = _read_shape(subject)
    info = source_data.read_info(subject)

    def signals(device: str, table: tuple, rates: dict[str, int]) -> list[Signal]:
        return [
            Signal.from_loader(
                name=name,
                spec=spec,
                time_axis=RegularAxis.from_rate_hz(rates[key]),
                n_values=shape.lengths[device, key],
                loader=partial(reader.read, subject, device, key, column),
            )
            for key, column, name, spec in table
        ]

    chest_rates = dict.fromkeys(source_data.CHEST_SIGNALS, source_data.CHEST_RATE_HZ)
    chest = Source(
        _RESPIBAN,
        signals=signals("chest", _CHEST, chest_rates),
        annotations=[Annotation("device", value=_RESPIBAN), Annotation("placement", value="chest")],
    )
    heart_rate = _heart_rate(subject, shape.start_unix_s, shape.duration_us)
    hr_offset_us = heart_rate.time_axis.offset_us if isinstance(heart_rate.time_axis, RegularAxis) else 0
    hr_end_us = hr_offset_us + heart_rate.n_values * 1_000_000
    wrist = Source(
        _E4,
        signals=[*signals("wrist", _WRIST, source_data.WRIST_RATES_HZ), heart_rate],
        annotations=[Annotation("device", value=_E4), Annotation("placement", value="non-dominant wrist")],
    )
    annotations = [
        Annotation("subject_ids", value=[subject.subject_id]),
        Annotation("age", value=info.age, unit=ureg.year),
        Annotation("height", value=info.height_cm, unit=ureg.centimeter),
        Annotation("weight", value=info.weight_kg, unit=ureg.kilogram),
        Annotation("gender", value=info.gender),
        Annotation("dominant_hand", value=info.dominant_hand),
        *(
            Annotation("condition", value=condition, span=TimeInterval.micros(start_us, end_us))
            for start_us, end_us, condition in shape.conditions
        ),
    ]
    if info.notes is not None:
        annotations.append(Annotation("data_quality_notes", value=info.notes, description=_NOTES_DESCRIPTION))
    return Record(
        start_time=TimeOrigin(round(shape.start_unix_s * 1_000_000)),
        sources=[chest, wrist],
        time_span=TimeInterval.micros(0, max(shape.duration_us, hr_end_us)),
        annotations=annotations,
        metadata={"subject": subject.subject_id},
    )


class WesadConnector(BaseConnector[Path]):
    """Build WESAD from its pinned archive."""

    async def download_async(self, cache_dir: Path) -> Path:
        """Download and extract the WESAD archive that the dataset card pins by its SHA-256.

        Returns:
            The extracted ``WESAD`` directory, which holds one folder per subject.

        Raises:
            TimeNetConnectorError: If the card's ``source_revision`` is not ``sha256:`` and a digest, or if
                a subject's file is missing.
        """
        revision = self.metadata().source_revision or ""
        sha256 = revision.removeprefix("sha256:")
        if sha256 == revision:
            raise TimeNetConnectorError(f"the dataset card's source_revision must start with sha256:, got {revision!r}")
        root = await ensure_archive(ARCHIVE_URL, cache_dir, filename=_ARCHIVE_FILENAME, sha256=sha256)
        # find_dir_containing returns the folder that holds S2.pkl; the release is the one above it.
        release = find_dir_containing(root, "S2/S2.pkl").parent
        source_data.find_subjects(release)  # the digest covers the archive, not a cached extraction
        return release

    def convert(self, root: Path, /) -> TimeFDataset:
        """Convert the extracted release to one record per subject.

        Args:
            root: The extracted ``WESAD`` directory.

        Returns:
            The dataset, with 15 records and no tasks.
        """
        reader = _PickleReader()
        dataset = TimeFDataset(metadata=self.metadata())
        for subject in source_data.find_subjects(root):
            dataset.add_record(_build_record(subject, reader))
        return dataset


CONNECTOR = WesadConnector
