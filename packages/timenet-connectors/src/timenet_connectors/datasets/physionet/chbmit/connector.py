"""The CHB-MIT connector.

The release holds one directory for each case. An EDF file with a seizure has a ``.seizures``
file beside it, which marks the onset and the end of each seizure. ``RECORDS`` lists every EDF
file, and ``SUBJECT-INFO`` states the sex and the age of the subject of each case.

Each EDF file becomes one record. The records of a case share one ``TimeOrigin``, at the start of
the earliest file of the case, and each file starts at its offset from it, which the EDF header
clocks give. Each record gets one exhaustive localization task with its seizures. chb24_21 is left
out, and chb24 has no subject (see README.md).
"""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import timedelta
import math
from pathlib import Path

from timenet.dataset import Record, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    US_PER_S,
    Annotation,
    LocalizationMode,
    TemporalLocalizationTask,
    TimeInterval,
    TimeOrigin,
)
from timenet_connectors.bases.edf import reader, timeseries
from timenet_connectors.bases.physionet import BasePhysioNetConnector
from timenet_connectors.datasets.physionet.chbmit.channels import select_channels
from timenet_connectors.datasets.physionet.chbmit.seizures import SEIZURES_SUFFIX, read_seizure_intervals
from timenet_connectors.download import Artifact, download_files


_BUCKET_ROOT = "s3://physionet-open/chbmit/1.0.0"

# The checksum file of the release pins every other file the connector downloads.
_SHA256SUMS_URL = f"{_BUCKET_ROOT}/SHA256SUMS.txt"
_SHA256SUMS_SHA256 = "f1698efeb9fef887e55cedf6eda13386d9a888db663aec48b2aa194b7b753d2b"

# The cases the connector builds: every case of the release, chb01 to chb24.
CASES = tuple(f"chb{number:02d}" for number in range(1, 25))

# Its .seizures file starts its seizure at 2404 s and its summary at 2804 s, so the release does not
# say where that seizure is.
_LEFT_OUT_EDF_FILES = frozenset({"chb24/chb24_21.edf"})

# SUBJECT-INFO has no row for chb24, so nobody states its subject, sex or age.
_CASES_WITHOUT_SUBJECT = frozenset({"chb24"})

# The rate of every signal of the release, in which the .seizures files count their times.
_SAMPLING_RATE_HZ = 256

# The annotation key of a marked seizure. A derived dataset reads the seizures of a record by it.
SEIZURE_KEY = "seizure"

# chb21 is chb01, recorded 1.5 years later. Every other case but chb24 is its own subject.
_SUBJECT_OF_CASE = {"chb21": "chb01"}

_SOURCE_NAME = "CHB-MIT scalp EEG"

_RECORDING_START_DESCRIPTION = (
    "The start of the file as its EDF header states it, with no time zone. The release replaced each real date "
    "with a surrogate, and kept the time between the files of a case."
)

# The release file that lists every EDF file, one path such as ``chb01/chb01_03.edf`` on each line.
_RECORDS = "RECORDS"

# The release file that states the sex and the age of the subject of each case.
_SUBJECT_INFO = "SUBJECT-INFO"
_SUBJECT_INFO_COLUMNS = ("Case", "Gender", "Age (years)")
_SEX_OF_GENDER = {"F": "female", "M": "male"}
_SEX_DESCRIPTION = "The subject's sex, as the release's SUBJECT-INFO states it (column Gender)."
_AGE_DESCRIPTION = "The subject's age in years when the case was recorded, as the release's SUBJECT-INFO states it."


@dataclass(frozen=True)
class ChbMitCase:
    """The fetched files of one case."""

    case_id: str
    """The case as the release names it, such as ``chb01``."""
    edf_paths: tuple[Path, ...]
    """Its EDF files in name order. An EDF file with a seizure has its ``.seizures`` file beside it."""

    @property
    def subject_id(self) -> str | None:
        """The subject this case recorded, or None if the release does not say. Two cases can share one."""
        if self.case_id in _CASES_WITHOUT_SUBJECT:
            return None

        return _SUBJECT_OF_CASE.get(self.case_id, self.case_id)


@dataclass(frozen=True)
class ChbMitSource:
    """A small handle to the fetched release, by path."""

    cases: tuple[ChbMitCase, ...]
    """The fetched files of each case."""
    subject_info_path: Path
    """``SUBJECT-INFO``: the sex and age of the subject of each case from chb01 to chb23."""
    records_path: Path
    """``RECORDS``: every EDF file of the release."""


@dataclass(frozen=True)
class _SexAndAge:
    """What ``SUBJECT-INFO`` states about the subject of one case."""

    sex: str
    age_years: float


def _parse_checksums(path: Path) -> dict[str, str]:
    """Read ``SHA256SUMS.txt`` and return the digest of each file, keyed by its path inside the release."""
    checksums = {}
    # The file is pinned by its digest, so each line is known to hold a digest and a path.
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, release_path = line.split()
        checksums[release_path] = digest
    return checksums


def _read_subject_info(path: Path) -> dict[str, _SexAndAge]:
    """Read ``SUBJECT-INFO`` and return the sex and age of the subject of each case it lists, keyed by case ID."""
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines or tuple(lines[0].split("\t")) != _SUBJECT_INFO_COLUMNS:
        raise TimeNetConnectorError(f"{path}: does not start with the columns {list(_SUBJECT_INFO_COLUMNS)}")

    sex_and_age_of_case: dict[str, _SexAndAge] = {}
    for line in lines[1:]:
        cells = [cell.strip() for cell in line.split("\t")]
        if (
            len(cells) != len(_SUBJECT_INFO_COLUMNS)
            or cells[0] in sex_and_age_of_case
            or cells[1] not in _SEX_OF_GENDER
        ):
            raise TimeNetConnectorError(f"{path}: a row that is not a new case, F or M, and an age: {line!r}")

        case_id, gender, age = cells
        if case_id in _CASES_WITHOUT_SUBJECT:
            raise TimeNetConnectorError(
                f"{path}: states a subject for {case_id}, which the connector builds without one"
            )

        try:
            age_years = float(age)
        except ValueError:
            age_years = math.nan
        if not math.isfinite(age_years) or age_years < 0:
            raise TimeNetConnectorError(f"{path}: {case_id} states the age {age!r}, not a number of years")

        sex_and_age_of_case[case_id] = _SexAndAge(sex=_SEX_OF_GENDER[gender], age_years=age_years)
    return sex_and_age_of_case


def _read_listed_edf_names(path: Path) -> dict[str, list[str]]:
    """Read ``RECORDS`` and return the names of the EDF files it lists, keyed by case ID, without the left-out ones."""
    seen_lines: set[str] = set()
    edf_names: dict[str, list[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        case_id, slash, edf_name = line.partition("/")
        if not case_id or not slash or "/" in edf_name or not edf_name.endswith(".edf") or line in seen_lines:
            raise TimeNetConnectorError(f"{path}: a line that is not a new '<case>/<name>.edf': {line!r}")

        seen_lines.add(line)
        if line not in _LEFT_OUT_EDF_FILES:
            edf_names.setdefault(case_id, []).append(edf_name)
    return edf_names


def _iter_case_files(checksums: dict[str, str], case_id: str, suffix: str) -> Iterator[str]:
    """Give the release path of each file of a case with a suffix, in name order, except the left-out EDF files."""
    yield from sorted(
        path
        for path in checksums
        if path.startswith(f"{case_id}/")
        and path.endswith(suffix)
        and path.removesuffix(SEIZURES_SUFFIX) not in _LEFT_OUT_EDF_FILES
    )


def _check_sampling_rate(file: reader.EdfFile) -> None:
    """Refuse an EDF file with a signal at another rate than 256 Hz, the rate the ``.seizures`` files count in."""
    rates_hz = {samples / file.header.record_duration for samples in file.header.samples_per_record}
    if rates_hz != {_SAMPLING_RATE_HZ}:
        raise TimeNetConnectorError(
            f"{file.path}: its signals have the rates {sorted(map(float, rates_hz))} Hz, not {_SAMPLING_RATE_HZ} Hz"
        )


def _check_seizures_inside_edf_file(seizures_path: Path, seizures: tuple[TimeInterval, ...], duration_us: int) -> None:
    """Refuse a ``.seizures`` file that ends a seizure after its EDF file ends."""
    last_end_us = max((seizure.end_us for seizure in seizures), default=0)
    if last_end_us > duration_us:
        raise TimeNetConnectorError(
            f"{seizures_path}: ends a seizure at {last_end_us / US_PER_S:g} s, after the EDF file ends at "
            f"{duration_us / US_PER_S} s"
        )


def _add_case_records_and_tasks(
    dataset: TimeFDataset, case: ChbMitCase, sex_and_age: _SexAndAge | None, listed_edf_names: list[str]
) -> None:
    """Add one record for each EDF file of a case, each with a localization task that asks where its seizures are."""
    # The case start is the earliest file, so a case that misses a file could start too late.
    edf_names = sorted(path.name for path in case.edf_paths)
    if edf_names != sorted(listed_edf_names):
        raise TimeNetConnectorError(
            f"{case.case_id}: the case holds the EDF files {edf_names}, and {_RECORDS} lists "
            f"{sorted(listed_edf_names)} once each"
        )

    files = [reader.open_edf(path) for path in case.edf_paths]
    # The first file in name order is not always the first in time: chb03_25 starts before
    # chb03_24, and chb02_16+ sorts before chb02_16. The earliest header clock starts the case.
    case_start = min(file.header.start_time for file in files)
    # No timestamp, because the header dates are surrogates. Sharing the origin keeps the gaps.
    case_origin = TimeOrigin()
    for file in files:
        _check_sampling_rate(file)
        channels = select_channels(file.header.signals, file.header.units, file.path.name)
        offset_us = (file.header.start_time - case_start) // timedelta(microseconds=1)
        series = timeseries.build_channels(file, channels, offset_us=offset_us)

        duration_us = reader.compute_signal_end_microseconds(file.header)
        # An EDF file with no .seizures file has no seizure (see README.md). A .seizures file
        # states each seizure from the start of its EDF file.
        seizures_path = file.path.with_name(f"{file.path.name}{SEIZURES_SUFFIX}")
        seizures_in_file = read_seizure_intervals(seizures_path, _SAMPLING_RATE_HZ) if seizures_path.exists() else ()
        _check_seizures_inside_edf_file(seizures_path, seizures_in_file, duration_us)
        seizures = [
            TimeInterval.micros(offset_us + seizure.start_us, offset_us + seizure.end_us)
            for seizure in seizures_in_file
        ]
        record = Record(
            sources=[Source(_SOURCE_NAME, signals=series)],
            start_time=case_origin,
            time_span=TimeInterval.micros(offset_us, offset_us + duration_us),
            annotations=[
                *([] if case.subject_id is None else [Annotation("subject_ids", value=[case.subject_id])]),
                *(
                    []
                    if sex_and_age is None
                    else [
                        Annotation("sex", value=sex_and_age.sex, description=_SEX_DESCRIPTION),
                        Annotation("age", value=sex_and_age.age_years, unit="year", description=_AGE_DESCRIPTION),
                    ]
                ),
                Annotation(
                    "recording_start_local",
                    value=file.header.start_time.isoformat(),
                    description=_RECORDING_START_DESCRIPTION,
                ),
                *(Annotation(SEIZURE_KEY, span=seizure) for seizure in seizures),
            ],
            metadata={"case_id": case.case_id, "file_name": file.path.name},
        )
        dataset.add_record(record)
        # Exhaustive: the release marks every seizure (see README.md), so a file with no
        # seizure gets an empty target. The release defines no split.
        dataset.add_task(TemporalLocalizationTask(inputs=[record], targets=seizures, mode=LocalizationMode.EXHAUSTIVE))


class ChbMitConnector(BasePhysioNetConnector[ChbMitSource]):
    """Connector for the CHB-MIT Scalp EEG Database (PhysioNet ``chbmit`` 1.0.0)."""

    async def download_async(self, cache_dir: Path) -> ChbMitSource:  # ruff: ignore[no-self-use]
        """Get the EDF files and the ``.seizures`` files of each case (about 42 GB in total)."""
        root = cache_dir / "chbmit-1.0.0"
        (checksums_path,) = await download_files(
            [Artifact(url=_SHA256SUMS_URL, dest=root / "SHA256SUMS.txt", sha256=_SHA256SUMS_SHA256)]
        )
        checksums = _parse_checksums(checksums_path)

        cases: list[ChbMitCase] = []
        artifacts = [
            Artifact(url=f"{_BUCKET_ROOT}/{release_path}", dest=root / release_path, sha256=checksums[release_path])
            for release_path in (_SUBJECT_INFO, _RECORDS)
        ]
        for case_id in CASES:
            edf_files = tuple(_iter_case_files(checksums, case_id, ".edf"))
            seizures_files = tuple(_iter_case_files(checksums, case_id, f".edf{SEIZURES_SUFFIX}"))
            for release_path in (*edf_files, *seizures_files):
                artifacts.append(
                    Artifact(
                        url=f"{_BUCKET_ROOT}/{release_path}", dest=root / release_path, sha256=checksums[release_path]
                    )
                )

            cases.append(
                ChbMitCase(case_id=case_id, edf_paths=tuple(root / release_path for release_path in edf_files))
            )

        await download_files(artifacts)
        return ChbMitSource(cases=tuple(cases), subject_info_path=root / _SUBJECT_INFO, records_path=root / _RECORDS)

    def convert(self, source: ChbMitSource) -> TimeFDataset:
        """Turn the fetched release into a TimeNet dataset with one record for each EDF file."""
        dataset = TimeFDataset(metadata=self.metadata())
        case_ids = [case.case_id for case in source.cases]
        if len(set(case_ids)) != len(case_ids):
            raise TimeNetConnectorError(f"the source holds a case more than once: {case_ids}")

        sex_and_age_of_case = _read_subject_info(source.subject_info_path)
        listed_edf_names = _read_listed_edf_names(source.records_path)
        for case in source.cases:
            # By case, not by subject: chb21 is chb01 at another age.
            sex_and_age = sex_and_age_of_case.get(case.case_id)
            if sex_and_age is None and case.case_id not in _CASES_WITHOUT_SUBJECT:
                raise TimeNetConnectorError(f"{source.subject_info_path}: states no sex and age for {case.case_id}")
            _add_case_records_and_tasks(dataset, case, sex_and_age, listed_edf_names.get(case.case_id, []))
        return dataset


CONNECTOR = ChbMitConnector
