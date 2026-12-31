"""The CHB-MIT connector.

The release holds one directory for each case. An EDF file with a seizure has a ``.seizures``
file beside it, which marks the onset and the end of each seizure. ``SHA256SUMS.txt`` lists every
file with its digest, and ``SUBJECT-INFO`` states the sex and the age of the subject of each case.

Each EDF file becomes one record. The records of a case share one ``TimeOrigin``, at the start of
the earliest file of the case, and each file starts at its offset from it, which the EDF header
clocks give. Each record gets one exhaustive localization task with its seizures. chb24_21 is left
out, and chb24 has no subject (see README.md).
"""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import timedelta
import math
from pathlib import Path

from timenet.connectors import BaseConnector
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
from timenet_connectors.datasets.physionet.chbmit.channels import select_channels
from timenet_connectors.datasets.physionet.chbmit.seizures import SEIZURES_SUFFIX, read_seizure_intervals
from timenet_connectors.download import Artifact, download_files


_BUCKET_ROOT = "s3://physionet-open/chbmit/1.0.0"

# The checksum file of the release lists every file, and pins every other file the connector downloads.
_SHA256SUMS = "SHA256SUMS.txt"
_SHA256SUMS_URL = f"{_BUCKET_ROOT}/{_SHA256SUMS}"
_SHA256SUMS_SHA256 = "f1698efeb9fef887e55cedf6eda13386d9a888db663aec48b2aa194b7b753d2b"

# The cases the connector builds: every case of the release, chb01 to chb24.
CASES = tuple(f"chb{number:02d}" for number in range(1, 25))

# Its .seizures file starts its seizure at 2404 s and its summary at 2804 s, so the release does not
# say where that seizure is.
_LEFT_OUT_EDF_FILES = frozenset({"chb24/chb24_21.edf"})

# SUBJECT-INFO has no row for chb24, so the connector gives it no subject, sex or age.
_CASES_WITHOUT_SUBJECT = frozenset({"chb24"})

# The annotation key of a marked seizure. A derived dataset reads the seizures of a record by it.
SEIZURE_KEY = "seizure"

# The release states no question in words, and the signals alone do not say what to locate.
SEIZURE_PROMPT = "When do seizures occur in this recording?"

# chb21 is chb01, recorded 1.5 years later. Every other case in SUBJECT-INFO is its own subject.
_SUBJECT_OF_CASE = {"chb21": "chb01"}

_SOURCE_NAME = "CHB-MIT scalp EEG"

_RECORDING_START_DESCRIPTION = (
    "The start of the file as its EDF header states it, with no time zone. The release replaced each real date "
    "with a surrogate, and kept the time between the files of a case."
)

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


@dataclass(frozen=True)
class ChbMitSource:
    """A small handle to the fetched release, by path."""

    cases: tuple[ChbMitCase, ...]
    """The fetched files of each case."""
    subject_info_path: Path
    """``SUBJECT-INFO``: the sex and age of the subject of each case from chb01 to chb23."""
    checksums_path: Path
    """``SHA256SUMS.txt``: every file of the release, with its digest."""


@dataclass(frozen=True)
class _Subject:
    """The subject of one case, with the sex and age that ``SUBJECT-INFO`` states for the case."""

    subject_id: str
    sex: str
    age_years: float

    def to_annotations(self) -> list[Annotation]:
        """Give the annotations that state the subject on each record of the case."""
        return [
            Annotation("subject_ids", value=[self.subject_id]),
            Annotation("sex", value=self.sex, description=_SEX_DESCRIPTION),
            Annotation("age", value=self.age_years, unit="year", description=_AGE_DESCRIPTION),
        ]


@dataclass(frozen=True)
class _ReleaseFiles:
    """The files that ``SHA256SUMS.txt`` lists, each with its digest."""

    digest_of_path: Mapping[str, str]
    """The digest of each file, keyed by its path inside the release, such as ``chb01/chb01_03.edf``."""

    def has_file(self, release_path: str) -> bool:
        """Whether the release lists a file at this path."""
        return release_path in self.digest_of_path

    def case_files(self, case_id: str, suffix: str) -> list[str]:
        """Return the path of each file of a case with a suffix, in name order, except the left-out EDF files."""
        return sorted(
            path
            for path in self.digest_of_path
            if path.startswith(f"{case_id}/")
            and path.endswith(suffix)
            and path.removesuffix(SEIZURES_SUFFIX) not in _LEFT_OUT_EDF_FILES
        )

    def artifact(self, root: Path, release_path: str) -> Artifact:
        """Return the download of one listed file to its place under ``root``, pinned by its digest."""
        return Artifact(
            url=f"{_BUCKET_ROOT}/{release_path}", dest=root / release_path, sha256=self.digest_of_path[release_path]
        )


def _read_release_files(path: Path) -> _ReleaseFiles:
    """Read ``SHA256SUMS.txt``."""
    digest_of_path = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match line.split():
            case [digest, release_path]:
                digest_of_path[release_path] = digest
            case _:
                raise TimeNetConnectorError(f"{path}: a line that is not a digest and a path: {line!r}")
    return _ReleaseFiles(digest_of_path=digest_of_path)


def _read_subject_info(path: Path) -> dict[str, _Subject]:
    """Read ``SUBJECT-INFO`` and return the subject of each case it lists, keyed by case ID."""
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines or tuple(lines[0].split("\t")) != _SUBJECT_INFO_COLUMNS:
        raise TimeNetConnectorError(f"{path}: does not start with the columns {list(_SUBJECT_INFO_COLUMNS)}")

    subject_of_case: dict[str, _Subject] = {}
    for line in lines[1:]:
        cells = [cell.strip() for cell in line.split("\t")]
        if len(cells) != len(_SUBJECT_INFO_COLUMNS) or cells[0] in subject_of_case or cells[1] not in _SEX_OF_GENDER:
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

        # By case, not by subject: chb21 is chb01 at another age.
        subject_of_case[case_id] = _Subject(
            subject_id=_SUBJECT_OF_CASE.get(case_id, case_id), sex=_SEX_OF_GENDER[gender], age_years=age_years
        )
    return subject_of_case


def _check_case_holds_its_listed_files(case: ChbMitCase, release_files: _ReleaseFiles) -> None:
    """Refuse a case that does not hold each EDF file that ``SHA256SUMS.txt`` lists for it, once."""
    # The case start is the earliest file, so a case that misses a file could start too late.
    edf_names = sorted(path.name for path in case.edf_paths)
    listed_edf_names = [
        path.removeprefix(f"{case.case_id}/") for path in release_files.case_files(case.case_id, ".edf")
    ]
    if not listed_edf_names:
        raise TimeNetConnectorError(f"{case.case_id}: {_SHA256SUMS} lists no EDF file for the case")
    if edf_names != listed_edf_names:
        raise TimeNetConnectorError(
            f"{case.case_id}: the case holds the EDF files {edf_names}, and {_SHA256SUMS} lists "
            f"{listed_edf_names} once each"
        )


def _read_seizures_of_file(
    file: reader.EdfFile, case_id: str, release_files: _ReleaseFiles
) -> tuple[TimeInterval, ...]:
    """Read the seizures of one EDF file, from its start. A file with no listed ``.seizures`` file has none."""
    seizures_path = file.path.with_name(f"{file.path.name}{SEIZURES_SUFFIX}")
    # A missing .seizures file would read as no seizure, so it must be there exactly when listed.
    is_listed = release_files.has_file(f"{case_id}/{seizures_path.name}")
    if is_listed != seizures_path.exists():
        state = "lists it, and it is missing" if is_listed else "does not list it, and it is there"
        raise TimeNetConnectorError(f"{seizures_path}: {_SHA256SUMS} {state}")
    if not is_listed:
        return ()

    seizures = read_seizure_intervals(seizures_path)
    duration_us = reader.compute_signal_end_microseconds(file.header)
    if seizures and seizures[-1].end_us > duration_us:
        raise TimeNetConnectorError(
            f"{seizures_path}: ends a seizure at {seizures[-1].end_us / US_PER_S:g} s, after the EDF file ends at "
            f"{duration_us / US_PER_S} s"
        )
    return seizures


def _record_annotations(
    file: reader.EdfFile, subject: _Subject | None, seizures: tuple[TimeInterval, ...]
) -> list[Annotation]:
    """Give the annotations of the record of one EDF file: its subject, its header clock and its seizures."""
    return [
        *([] if subject is None else subject.to_annotations()),
        Annotation(
            "recording_start_local", value=file.header.start_time.isoformat(), description=_RECORDING_START_DESCRIPTION
        ),
        *(Annotation(SEIZURE_KEY, span=seizure) for seizure in seizures),
    ]


def _add_case_records_and_tasks(
    dataset: TimeFDataset, case: ChbMitCase, subject: _Subject | None, release_files: _ReleaseFiles
) -> None:
    """Add one record for each EDF file of a case, each with a localization task that asks where its seizures are."""
    _check_case_holds_its_listed_files(case, release_files)
    files = [reader.open_edf(path) for path in case.edf_paths]
    # The first file in name order is not always the first in time: chb03_25 starts before
    # chb03_24, and chb02_16+ sorts before chb02_16. The earliest header clock starts the case.
    case_start = min(file.header.start_time for file in files)
    # No timestamp, because the header dates are surrogates. Sharing the origin keeps the gaps.
    case_origin = TimeOrigin()
    for file in files:
        offset_us = (file.header.start_time - case_start) // timedelta(microseconds=1)
        channels = select_channels(file.header.signals, file.header.units, file.path.name)
        # A .seizures file states each seizure from the start of its EDF file.
        seizures = tuple(
            TimeInterval.micros(offset_us + seizure.start_us, offset_us + seizure.end_us)
            for seizure in _read_seizures_of_file(file, case.case_id, release_files)
        )
        record = Record(
            sources=[Source(_SOURCE_NAME, signals=timeseries.build_channels(file, channels, offset_us=offset_us))],
            start_time=case_origin,
            time_span=TimeInterval.micros(offset_us, offset_us + reader.compute_signal_end_microseconds(file.header)),
            annotations=_record_annotations(file, subject, seizures),
            metadata={"case_id": case.case_id, "file_name": file.path.name},
        )
        dataset.add_record(record)
        # Exhaustive: the release marks every seizure (see README.md), so a file with no
        # seizure gets an empty target. The release defines no split.
        dataset.add_task(
            TemporalLocalizationTask(
                inputs=[record], prompt=SEIZURE_PROMPT, targets=seizures, mode=LocalizationMode.EXHAUSTIVE
            )
        )


class ChbMitConnector(BaseConnector[ChbMitSource]):
    """Connector for the CHB-MIT Scalp EEG Database (PhysioNet ``chbmit`` 1.0.0)."""

    async def download_async(self, cache_dir: Path) -> ChbMitSource:  # ruff: ignore[no-self-use]
        """Get the EDF files and the ``.seizures`` files of each case (about 42 GB in total)."""
        root = cache_dir / "chbmit-1.0.0"
        (checksums_path,) = await download_files(
            [Artifact(url=_SHA256SUMS_URL, dest=root / _SHA256SUMS, sha256=_SHA256SUMS_SHA256)]
        )
        release_files = _read_release_files(checksums_path)

        cases: list[ChbMitCase] = []
        artifacts = [release_files.artifact(root, _SUBJECT_INFO)]
        for case_id in CASES:
            edf_files = release_files.case_files(case_id, ".edf")
            seizures_files = release_files.case_files(case_id, f".edf{SEIZURES_SUFFIX}")
            artifacts += [release_files.artifact(root, path) for path in (*edf_files, *seizures_files)]
            cases.append(ChbMitCase(case_id=case_id, edf_paths=tuple(root / path for path in edf_files)))

        await download_files(artifacts)
        return ChbMitSource(cases=tuple(cases), subject_info_path=root / _SUBJECT_INFO, checksums_path=checksums_path)

    def convert(self, source: ChbMitSource) -> TimeFDataset:
        """Turn the fetched release into a TimeNet dataset with one record for each EDF file."""
        dataset = TimeFDataset(metadata=self.metadata())
        case_ids = [case.case_id for case in source.cases]
        if len(set(case_ids)) != len(case_ids):
            raise TimeNetConnectorError(f"the source holds a case more than once: {case_ids}")

        subject_of_case = _read_subject_info(source.subject_info_path)
        release_files = _read_release_files(source.checksums_path)
        for case in source.cases:
            subject = subject_of_case.get(case.case_id)
            if subject is None and case.case_id not in _CASES_WITHOUT_SUBJECT:
                raise TimeNetConnectorError(f"{source.subject_info_path}: states no sex and age for {case.case_id}")
            _add_case_records_and_tasks(dataset, case, subject, release_files)
        return dataset


CONNECTOR = ChbMitConnector
