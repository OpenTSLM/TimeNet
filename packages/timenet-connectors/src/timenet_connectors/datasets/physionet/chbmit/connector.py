"""The CHB-MIT connector: scalp EEG of children with epilepsy, with every seizure marked.

The release holds one directory for each case. A case is days of EEG from one child, recorded as a
sequence of EDF files with gaps between them. ``chbNN-summary.txt`` beside the files lists, for
each file, its channels and the onset and end of each seizure in seconds from the file start.

One record is one EDF file, and not one case. An EDF file is continuous, and the gaps between the
files of a case range from 2 s to four days. TimeNet has no axis yet that holds one signal with
gaps in it (TNET-167). A record for each case would therefore need one source for each file, and
its exhaustive seizure task would state that no seizure happened in time that nobody recorded.
Instead, the records of one case share one origin, the start of the earliest file of the case,
and each file starts at its offset from it. A consumer thus sees the files of a case on one
timeline, with each gap.

The EDF headers state surrogate dates: the release replaced each real date, and kept the time
between the files of a case. The shared origin therefore has no timestamp. The connector reads
the header clock to place each file, and keeps it as the ``recording_start_local`` annotation,
whose description says that the date is a surrogate.

The connector adds only what the release states. Each record gets one task: where are its
seizures? The task is exhaustive. The dataset page says that the start and end of each seizure is
annotated, and the paper that ships with the release describes the marks of its own, closely
related data set as "events that were judged to be clinical seizures by experts".
Each summary states the number of seizures of each file, zero included, and the parser checks the
seizures it lists against that number. The release defines no split, so no task has one. Each
record names its subject, so a derived dataset can split by subject.

chb24 is left out. Its summary leaves out 10 of its 22 files, so for those files the release
states no seizure count, and the one file where a ``.seizures`` file and a summary disagree is in
chb24. ``SUBJECT-INFO`` has no row for it either. The cases chb01 to chb23 hold the 182 seizures
that the dataset page states for the original 23 cases.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import timedelta
from pathlib import Path

from timenet.dataset import Record, Source, TimeFDataset
from timenet.errors import TimeFFormatError, TimeNetDownloadError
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
from timenet_connectors.datasets.physionet.chbmit.summary import CaseSummary
from timenet_connectors.download import Artifact, download_files


_BUCKET_ROOT = "s3://physionet-open/chbmit/1.0.0"

# The checksum file of the release pins every other file the connector downloads.
SHA256SUMS_URL = f"{_BUCKET_ROOT}/SHA256SUMS.txt"
SHA256SUMS_SHA256 = "f1698efeb9fef887e55cedf6eda13386d9a888db663aec48b2aa194b7b753d2b"

# The cases the connector builds: chb01 to chb23. See the module docstring for chb24.
CASES = tuple(f"chb{number:02d}" for number in range(1, 24))

# The annotation key of a marked seizure. A derived dataset reads the seizures of a record by it.
SEIZURE_KEY = "seizure"

# chb21 is chb01, recorded 1.5 years later. Every other case is its own subject.
_SUBJECT_OF_CASE = {"chb21": "chb01"}

_SOURCE_NAME = "CHB-MIT scalp EEG"

_RECORDING_START_DESCRIPTION = (
    "The start of the file as its EDF header states it, with no time zone. The release replaced each real date "
    "with a surrogate, and kept the time between the files of a case."
)

# A line of the checksum file holds a digest and a path.
_CHECKSUM_FIELDS = 2


@dataclass(frozen=True)
class ChbMitCase:
    """The fetched files of one case: its summary, and its EDF files in name order."""

    case_id: str
    summary_path: Path
    edf_paths: tuple[Path, ...]

    @property
    def subject_id(self) -> str:
        """The child this case recorded. Two cases can share one."""
        return _SUBJECT_OF_CASE.get(self.case_id, self.case_id)


@dataclass(frozen=True)
class ChbMitSource:
    """A small handle to the fetched release: the files of each case, by path."""

    cases: tuple[ChbMitCase, ...]


def parse_checksums(path: Path) -> dict[str, str]:
    """Read ``SHA256SUMS.txt``: one ``<digest> <path>`` line for each file of the release.

    Args:
        path: The checksum file.

    Returns:
        The digest of each file, keyed by its path inside the release.

    Raises:
        TimeNetDownloadError: If a line does not have that form.
    """
    checksums = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) != _CHECKSUM_FIELDS:
            raise TimeNetDownloadError(f"{path}: a line that is not '<sha256> <path>': {line!r}")

        digest, release_path = parts
        checksums[release_path] = digest
    return checksums


def _iter_case_files(checksums: dict[str, str], case_id: str) -> Iterator[str]:
    """Give the release path of every EDF file of one case, in name order.

    Yields:
        Paths such as ``chb01/chb01_03.edf``.
    """
    yield from sorted(path for path in checksums if path.startswith(f"{case_id}/") and path.endswith(".edf"))


class ChbMitConnector(BasePhysioNetConnector[ChbMitSource]):
    """Connector for the CHB-MIT Scalp EEG Database (PhysioNet ``chbmit`` 1.0.0)."""

    async def download_async(self, cache_dir: Path) -> ChbMitSource:  # ruff: ignore[no-self-use]
        """Get the summary and the EDF files of each case, each checked against its digest.

        The release is about 42 GB of separate files with no archive. The checksum file is
        pinned, and it pins every other file. A second run downloads no file it already holds.

        Args:
            cache_dir: The directory for the release.

        Returns:
            One :class:`ChbMitSource` handle.

        Raises:
            TimeNetDownloadError: If the checksum file lists no summary or no EDF file for a case.
        """
        root = cache_dir / "chbmit-1.0.0"
        (checksums_path,) = await download_files(
            [Artifact(url=SHA256SUMS_URL, dest=root / "SHA256SUMS.txt", sha256=SHA256SUMS_SHA256)]
        )
        checksums = parse_checksums(checksums_path)

        cases: list[ChbMitCase] = []
        artifacts: list[Artifact] = []
        for case_id in CASES:
            summary = f"{case_id}/{case_id}-summary.txt"
            edf_files = tuple(_iter_case_files(checksums, case_id))
            if summary not in checksums or not edf_files:
                raise TimeNetDownloadError(f"the checksum file lists no summary or no EDF file for {case_id}")

            for release_path in (summary, *edf_files):
                artifacts.append(
                    Artifact(
                        url=f"{_BUCKET_ROOT}/{release_path}", dest=root / release_path, sha256=checksums[release_path]
                    )
                )

            cases.append(
                ChbMitCase(
                    case_id=case_id,
                    summary_path=root / summary,
                    edf_paths=tuple(root / release_path for release_path in edf_files),
                )
            )

        await download_files(artifacts)
        return ChbMitSource(cases=tuple(cases))

    def convert(self, source: ChbMitSource) -> TimeFDataset:
        """Turn the fetched release into a dataset with one record for each EDF file.

        The records hold lazy signals, so this reads EDF headers and no sample.

        Args:
            source: The handle from :meth:`download`.

        Returns:
            The dataset, with one localization task for each record.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for case in source.cases:
            _add_case_records_and_tasks(dataset, case)
        return dataset


def _add_case_records_and_tasks(dataset: TimeFDataset, case: ChbMitCase) -> None:
    """Add one record for each EDF file of a case, each with the task that asks where its seizures are.

    Args:
        dataset: The dataset to add the records and tasks to.
        case: The fetched files of the case.

    Raises:
        TimeFFormatError: If the summary ends a seizure after the end of its file.
    """
    summary = CaseSummary.from_file(case.summary_path)
    # The files of one case stay open only while this function runs. The loaders reopen each file
    # when the writer reads it, so a build never holds the 664 files of the release open at once.
    files = [reader.open_edf(path) for path in case.edf_paths]
    # The first file in name order is not always the first in time: chb03_25 starts before
    # chb03_24, and chb02_16+ sorts before chb02_16. The earliest header clock starts the case.
    case_start = min(file.header.start_time for file in files)
    # No timestamp, because the header dates are surrogates. Sharing the origin keeps the gaps.
    case_origin = TimeOrigin()
    for file in files:
        entry = summary.entry_for(file.path.name)
        entry.check_channels(file.header.signals, file.path)
        channels = select_channels(file.header.signals, file.header.units, file.path.name)
        offset_us = (file.header.start_time - case_start) // timedelta(microseconds=1)
        series = timeseries.build_channels(file, channels, offset_us=offset_us)

        duration_us = reader.compute_signal_end_microseconds(file.header)
        if entry.seizures and entry.seizures[-1].end_us > duration_us:
            raise TimeFFormatError(
                f"{file.path}: the summary ends a seizure at {entry.seizures[-1].end_us // US_PER_S} s, after the "
                f"file ends at {duration_us / US_PER_S} s"
            )
        # The summary states each seizure from the start of its file.
        seizures = [
            TimeInterval.micros(offset_us + seizure.start_us, offset_us + seizure.end_us) for seizure in entry.seizures
        ]
        record = Record(
            sources=[Source(_SOURCE_NAME, signals=series)],
            start_time=case_origin,
            time_span=TimeInterval.micros(offset_us, offset_us + duration_us),
            annotations=[
                Annotation("subject_ids", value=[case.subject_id]),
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
        # Exhaustive: the release marks every seizure (see the module docstring), so a file with no
        # seizure gets an empty target. The release defines no split.
        dataset.add_task(TemporalLocalizationTask(inputs=[record], targets=seizures, mode=LocalizationMode.EXHAUSTIVE))


CONNECTOR = ChbMitConnector
