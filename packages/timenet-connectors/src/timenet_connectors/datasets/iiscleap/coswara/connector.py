"""Build original Coswara recordings from a pinned upstream repository revision."""

import asyncio
from collections.abc import Iterable
import csv
from itertools import groupby
from pathlib import Path
import re
import shutil
import tarfile

import httpx
from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, StrictStr

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Source, TimeFDataset
from timenet.errors import TimeFFormatError, TimeNetDownloadError
from timenet.json import JsonMapping
from timenet.types import Annotation
from timenet.values_backends import ValuesBackend
from timenet_connectors.download import Artifact, download_files
from timenet_connectors.sources.audio import audio_signal


REVISION = "4942c97e31de7180a93d17f2e7530a9c543cfd50"
REPOSITORY = "iiscleap/Coswara-Data"


class Participant(BaseModel):
    """Validate participant identity and age while preserving all released metadata."""

    model_config = ConfigDict(extra="allow")
    id: StrictStr = Field(pattern=r"^[A-Za-z0-9_-]+$")
    a: NonNegativeInt
    covid_status: StrictStr


class CoswaraConnector(BaseConnector[list[Path]]):
    """Keep every original recording, rather than only the HEARTS selection."""

    values_backend = ValuesBackend.ZARR

    def download(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """Download pinned split archives, metadata, and quality annotations.

        Returns:
            The extraction root.

        Raises:
            TimeNetDownloadError: If the repository listing is incomplete or contains no archives.
        """
        response = httpx.get(
            f"https://api.github.com/repos/{REPOSITORY}/git/trees/{REVISION}", params={"recursive": "1"}, timeout=60
        )
        response.raise_for_status()
        tree = response.json()
        names = sorted(entry["path"] for entry in tree["tree"] if entry["type"] == "blob")
        parts = [name for name in names if re.fullmatch(r"\d{8}/\d{8}\.tar\.gz\.[a-z]+", name)]
        if tree["truncated"] or not parts:
            raise TimeNetDownloadError("Coswara source listing is incomplete or has no recording archives")
        paths = [
            "combined_data.csv",
            *parts,
            *(name for name in names if re.fullmatch(r"annotations/[a-z-]+_labels\.csv", name)),
        ]
        asyncio.run(
            download_files(
                Artifact(f"https://raw.githubusercontent.com/{REPOSITORY}/{REVISION}/{name}", cache_dir / name)
                for name in paths
            )
        )
        for date, group in groupby(parts, key=lambda name: name.partition("/")[0]):
            _extract_archive(cache_dir, date, group)
        return [cache_dir]

    def convert(self, raw_refs: list[Path]) -> TimeFDataset:
        """Keep each audio file and its participant metadata without assigning tasks.

        Returns:
            The taskless original dataset.

        Raises:
            TimeFFormatError: If a participant is repeated, a recording has no participant or no audio is found.
        """
        root = raw_refs[0]
        people: dict[str, JsonMapping] = {}
        with (root / "combined_data.csv").open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                person = Participant.model_validate(row)
                if person.id in people:
                    raise TimeFFormatError(f"Coswara has multiple rows for participant {person.id}")
                people[person.id] = person.model_dump(mode="json")
        quality = _read_quality(root / "annotations")
        dataset = TimeFDataset(metadata=self.metadata())
        for subject, metadata in people.items():
            dataset.add_record(record=_participant_record(subject, metadata))
        recordings = sorted(path for path in (root / "audio").rglob("*.wav") if not path.name.startswith("."))
        if not recordings:
            raise TimeFFormatError("Coswara contains no waveform files")
        for path in recordings:
            subject = path.parent.name
            if subject not in people:
                raise TimeFFormatError(f"Coswara waveform {path} names an unknown participant")
            dataset.add_record(record=_audio_record(path, people[subject], quality))
        return dataset


def _extract_archive(cache_dir: Path, date: str, parts: Iterable[str]) -> None:
    """Join and extract one date's archive parts."""
    marker = cache_dir / f".{date}.extracted"
    if marker.exists():
        return
    archive_path = cache_dir / f"{date}.tar.gz"
    with archive_path.open("wb") as output:
        for name in parts:
            with (cache_dir / name).open("rb") as part:
                shutil.copyfileobj(part, output)
    with tarfile.open(archive_path) as archive:
        archive.extractall(cache_dir / "audio", filter="data")
    marker.touch()
    archive_path.unlink()


def _read_quality(directory: Path) -> dict[str, int]:
    """Read the released audio quality ratings.

    Returns:
        Ratings keyed by recording name.

    Raises:
        TimeFFormatError: If more than one rating is given for a recording.
    """
    quality = {}
    for path in sorted(directory.glob("*_labels.csv")):
        with path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle, skipinitialspace=True):
                name = row["FILENAME"]
                if name in quality:
                    raise TimeFFormatError(f"Coswara has multiple quality ratings for {name}")
                quality[name] = int(row["QUALITY"])
    return quality


def _participant_record(subject: str, metadata: JsonMapping) -> Record:
    """Build a participant's metadata record.

    Returns:
        The participant record.
    """
    return Record(
        sources=(Source(name="Participant metadata"),),
        metadata={"source_record_id": f"coswara-{subject}", "source_subject_id": subject, **metadata},
    )


def _audio_record(path: Path, metadata: JsonMapping, quality: dict[str, int]) -> Record:
    """Build one original audio record with participant metadata and quality.

    Returns:
        The audio record.
    """
    subject, kind = path.parent.name, path.stem
    record_id = f"coswara-{subject}-{kind}"
    signal = audio_signal(path)
    record = Record(
        sources=(Source(name=kind, signals=() if signal is None else (signal,)),),
        metadata={
            "source_record_id": record_id,
            "source_subject_id": subject,
            **metadata,
            "audio_type": kind,
            "audio_status": "empty" if signal is None else "available",
        },
    )
    rating = quality.get(f"{subject}_{kind}")
    if rating is not None:
        record.annotate(Annotation(key="audio_quality", value=rating))
    return record


CONNECTOR = CoswaraConnector
