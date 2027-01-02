"""Read and check the published WESAD files of one subject.

Each subject folder ``SX`` holds ``SX.pkl``, the authors' synchronized recording of both devices
with the study protocol labels, ``SX_readme.txt`` with the subject's information, and
``SX_E4_Data.zip`` with the Empatica E4's own files. The pickle is the source of every signal except
heart rate, which only the E4 files contain.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
import pickle  # ruff: ignore[suspicious-pickle-import] - WESAD publishes its synchronized recordings as pickles
import re
import zipfile

import numpy as np

from timenet.errors import TimeNetConnectorError
from timenet.types import US_PER_S


CHEST_RATE_HZ = 700
"""The RespiBAN's sampling rate, which the protocol labels share."""
WRIST_RATES_HZ = {"ACC": 32, "BVP": 64, "EDA": 4, "TEMP": 4}
"""The Empatica E4's sampling rate of each signal in the pickle, from the WESAD readme."""
CHEST_SIGNALS = ("ACC", "ECG", "EDA", "EMG", "Resp", "Temp")
"""The RespiBAN signals of the pickle. ``ACC`` has three columns, the others one."""
E4_ACC_UNITS_PER_G = 64
"""The E4 stores acceleration in units of 1/64 g."""

CONDITIONS = {1: "baseline", 2: "stress", 3: "amusement", 4: "meditation"}
"""The protocol label codes that the readme defines. It says to ignore 0 (transient) and 5 to 7."""
IGNORED_LABELS = frozenset({0, 5, 6, 7})

SUBJECTS = ("S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11", "S13", "S14", "S15", "S16", "S17")
"""The 15 subjects of the release. S1 and S12 were discarded for sensor malfunction."""

_PROBE = 64
"""How many wrist acceleration samples locate the pickle's start in the raw E4 file."""


@dataclass(frozen=True)
class Subject:
    """The files of one subject."""

    subject_id: str
    folder: Path

    @property
    def pickle_path(self) -> Path:
        """The synchronized recording."""
        return self.folder / f"{self.subject_id}.pkl"

    @property
    def readme_path(self) -> Path:
        """The subject's information."""
        return self.folder / f"{self.subject_id}_readme.txt"

    @property
    def e4_path(self) -> Path:
        """The Empatica E4's own files."""
        return self.folder / f"{self.subject_id}_E4_Data.zip"


def find_subjects(root: Path) -> list[Subject]:
    """Return the 15 subjects of an extracted release, in release order.

    Raises:
        TimeNetConnectorError: If a subject's folder or one of its files is missing.
    """
    subjects = [Subject(subject_id, root / subject_id) for subject_id in SUBJECTS]
    for subject in subjects:
        for path in (subject.pickle_path, subject.readme_path, subject.e4_path):
            if not path.is_file():
                raise TimeNetConnectorError(f"the WESAD release lacks {path}")
    return subjects


def read_pickle(subject: Subject) -> dict:
    """Read a subject's synchronized recording and check its layout.

    The pickle comes from the archive that the dataset card pins by its SHA-256, so it is the file the
    authors published. Python 2 wrote it, so its byte strings decode as Latin-1.

    Returns:
        The pickle's dictionary, with ``signal`` and ``label``.

    Raises:
        TimeNetConnectorError: If a signal or the labels are missing or have the wrong shape.
    """
    with subject.pickle_path.open("rb") as handle:
        payload = pickle.load(handle, encoding="latin1")  # ruff: ignore[suspicious-pickle-usage] - the pinned archive's own file
    try:
        chest, wrist, labels = payload["signal"]["chest"], payload["signal"]["wrist"], payload["label"]
    except (KeyError, TypeError) as error:
        raise TimeNetConnectorError(f"{subject.pickle_path}: not a WESAD recording ({error!r})") from error
    n_chest = len(labels)
    for name in CHEST_SIGNALS:
        _check_shape(subject, f"chest {name}", chest.get(name), n_chest, 3 if name == "ACC" else 1)
    duration_s = n_chest / CHEST_RATE_HZ
    for name, rate in WRIST_RATES_HZ.items():
        values = wrist.get(name)
        _check_shape(subject, f"wrist {name}", values, None, 3 if name == "ACC" else 1)
        # The devices are synchronized, so each wrist signal spans the chest recording to within a sample.
        if abs(len(values) / rate - duration_s) > 1 / rate:
            raise TimeNetConnectorError(
                f"{subject.pickle_path}: wrist {name} spans {len(values) / rate:.3f} s, the chest {duration_s:.3f} s"
            )
    return payload


_MATRIX_DIMS = 2
"""Each signal of the pickle is a matrix: one row per sample, one column per axis."""


def _check_shape(subject: Subject, name: str, values: object, n_rows: int | None, n_columns: int) -> None:
    array = np.asarray(values) if values is not None else None
    if (
        array is None
        or array.ndim != _MATRIX_DIMS
        or array.shape[1] != n_columns
        or (n_rows is not None and len(array) != n_rows)
    ):
        shape = None if array is None else array.shape
        raise TimeNetConnectorError(
            f"{subject.pickle_path}: {name} has shape {shape}, expected ({n_rows or 'N'}, {n_columns})"
        )


def condition_runs(labels: np.ndarray) -> Iterator[tuple[int, int, str]]:
    """Yield each run of one protocol condition as ``(start_us, end_us, condition)``.

    A run is a stretch of 700 Hz label samples with one code. Runs of the codes the readme says to
    ignore are skipped.

    Raises:
        TimeNetConnectorError: If the labels hold a code the readme does not define.
    """
    labels = np.asarray(labels).reshape(-1)
    unknown = set(np.unique(labels).tolist()) - set(CONDITIONS) - IGNORED_LABELS
    if unknown:
        raise TimeNetConnectorError(f"unknown WESAD protocol label codes: {sorted(unknown)}")
    edges = np.flatnonzero(np.diff(labels)) + 1
    starts = np.concatenate([[0], edges])
    ends = np.concatenate([edges, [len(labels)]])
    for start, end in zip(starts.tolist(), ends.tolist(), strict=True):
        condition = CONDITIONS.get(int(labels[start]))
        if condition is not None:
            yield _sample_us(start, CHEST_RATE_HZ), _sample_us(end, CHEST_RATE_HZ), condition


def _sample_us(index: int, rate_hz: int) -> int:
    """The time of a sample on the microsecond timeline, rounded to the nearest microsecond."""
    return round(index * US_PER_S / rate_hz)


@dataclass(frozen=True)
class SubjectInfo:
    """The personal information of ``SX_readme.txt``."""

    age: int
    height_cm: int
    weight_kg: int
    gender: str
    dominant_hand: str
    notes: str | None
    """The readme's additional notes on data quality, or ``None`` when it has none."""


_INFO_FIELDS = {"Age": "age", "Height (cm)": "height_cm", "Weight (kg)": "weight_kg"}


def read_info(subject: Subject) -> SubjectInfo:
    """Read the personal information and the additional notes of a subject's readme.

    Returns:
        The subject's information.

    Raises:
        TimeNetConnectorError: If a field of the personal information is missing or not a number.
    """
    text = subject.readme_path.read_text(encoding="utf-8", errors="replace")
    fields = dict(re.findall(r"^([^:\n#]+):[ \t]*(.*?)\s*$", text, flags=re.MULTILINE))
    try:
        numbers = {key: int(fields[label]) for label, key in _INFO_FIELDS.items()}
        gender, hand = fields["Gender"].lower(), fields["Dominant hand"].lower()
    except (KeyError, ValueError) as error:
        raise TimeNetConnectorError(
            f"{subject.readme_path}: missing or invalid personal information ({error!r})"
        ) from error
    notes = text.split("### Additional notes ###", 1)[1].strip() if "### Additional notes ###" in text else ""
    return SubjectInfo(gender=gender, dominant_hand=hand, notes=None if notes in {"", "-"} else notes, **numbers)


@dataclass(frozen=True)
class E4Csv:
    """One of the E4's own CSV files: its start time, its rate, and its values."""

    start_unix_s: float
    rate_hz: float
    values: np.ndarray


def read_e4_csv(subject: Subject, name: str) -> E4Csv:
    """Read ``name`` (such as ``HR.csv``) from a subject's E4 archive.

    The first row holds the start time in Unix seconds, the second the rate in Hz, one value per column.

    Returns:
        The file's start time, rate and values, one row per sample.

    Raises:
        TimeNetConnectorError: If the file is missing or malformed.
    """
    try:
        with zipfile.ZipFile(subject.e4_path) as archive:
            rows = [line for line in archive.read(name).decode("utf-8").splitlines() if line.strip()]
        start, rate = float(rows[0].split(",")[0]), float(rows[1].split(",")[0])
        values = np.array([[float(x) for x in row.split(",")] for row in rows[2:]], dtype=np.float64)
    except (KeyError, IndexError, ValueError, zipfile.BadZipFile) as error:
        raise TimeNetConnectorError(f"{subject.e4_path}: cannot read {name} ({error!r})") from error
    return E4Csv(start_unix_s=start, rate_hz=rate, values=values)


def recording_start_unix_s(subject: Subject, wrist_acc: np.ndarray) -> float:
    """Find the Unix time of the pickle's first sample.

    The pickle has no timestamps. Its wrist acceleration is a stretch of the E4's raw ``ACC.csv``, which
    does, so the stretch's position in that file gives the time.

    Returns:
        The Unix time in seconds.

    Raises:
        TimeNetConnectorError: If the pickle's wrist acceleration does not occur in ``ACC.csv``.
    """
    raw = read_e4_csv(subject, "ACC.csv")
    pickled = np.asarray(wrist_acc, dtype=np.float64)
    probe = pickled[:_PROBE]
    candidates = np.flatnonzero((raw.values[: len(raw.values) - len(pickled) + 1] == probe[0]).all(axis=1))
    for start in candidates.tolist():
        if np.array_equal(raw.values[start : start + len(pickled)], pickled):
            return raw.start_unix_s + start / raw.rate_hz
    raise TimeNetConnectorError(f"{subject.e4_path}: the pickle's wrist acceleration does not occur in ACC.csv")
