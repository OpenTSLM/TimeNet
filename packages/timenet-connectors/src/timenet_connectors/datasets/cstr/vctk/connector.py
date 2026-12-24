"""TimeF conversion for the VCTK 0.92 speech corpus."""

import asyncio
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, NonNegativeInt, StrictStr

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.values_backends import ValuesBackend
from timenet_connectors.download import ensure_archive, find_dir_containing
from timenet_connectors.sources.audio import audio_signal


URL = "https://datashare.ed.ac.uk/bitstream/handle/10283/3443/VCTK-Corpus-0.92.zip"
SHA256 = "f96258be9fdc2cbff6559541aae7ea4f59df3fcaf5cf963aae5ca647357e359c"


class Speaker(BaseModel):
    """Speaker metadata with validated identifiers and free-form notes."""

    id: StrictStr = Field(pattern=r"^[A-Za-z0-9]+$")
    age: NonNegativeInt
    gender: Literal["F", "M"]
    accent: StrictStr
    notes: StrictStr = ""


class VctkConnector(BaseConnector[Path]):
    """Recordings from each microphone are kept at their original sampling rate."""

    values_backend = ValuesBackend.ZARR

    def download(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """The VCTK 0.92 archive is verified by checksum and extracted.

        Returns:
            The root directory of the extracted corpus.
        """
        root = asyncio.run(ensure_archive(URL, cache_dir, sha256=SHA256))
        return find_dir_containing(root, "speaker-info.txt")

    def convert(self, root: Path) -> TimeFDataset:
        """Microphone files are stored as separate records with speaker data and available transcripts.

        Returns:
            The dataset of original microphone recordings.

        Raises:
            TimeNetConnectorError: If no recordings are found or a speaker has no metadata.
        """
        speakers = _read_speakers(root / "speaker-info.txt")
        recordings = sorted((root / "wav48_silence_trimmed").glob("*/*.flac"))
        if not recordings:
            raise TimeNetConnectorError("VCTK contains no original FLAC recordings")
        dataset = TimeFDataset(metadata=self.metadata())
        for path in recordings:
            dataset.add_record(record=_record(root, path, speakers))
        return dataset


def _read_speakers(path: Path) -> dict[str, JsonMapping]:
    """Published speaker details are read into a lookup by speaker ID.

    Returns:
        Validated metadata keyed by speaker ID.

    Raises:
        TimeNetConnectorError: If a speaker ID is repeated.
    """
    speakers = {}
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        fields = dict(zip(("id", "age", "gender", "accent", "notes"), line.split(maxsplit=4), strict=False))
        speaker = Speaker.model_validate(fields)
        if speaker.id in speakers:
            raise TimeNetConnectorError(f"VCTK has multiple entries for speaker {speaker.id}")
        speakers[speaker.id] = speaker.model_dump(mode="json")
    return speakers


def _record(root: Path, path: Path, speakers: dict[str, JsonMapping]) -> Record:
    """A microphone file is linked to its speaker metadata and available transcript.

    Returns:
        The record for the microphone file.

    Raises:
        TimeNetConnectorError: If the speaker or microphone cannot be identified.
    """
    speaker_id = path.parent.name
    if speaker_id not in speakers:
        raise TimeNetConnectorError(f"VCTK recording {path.name} names an unknown speaker")
    utterance, _, microphone = path.stem.rpartition("_")
    if not utterance.startswith(f"{speaker_id}_") or microphone not in {"mic1", "mic2"}:
        raise TimeNetConnectorError(f"Invalid VCTK recording {path.name} for speaker {speaker_id}")
    record_id = f"vctk-{path.stem}"
    signal = audio_signal(path)
    transcript = root / "txt" / speaker_id / f"{utterance}.txt"
    metadata: JsonMapping = {
        "speaker": speakers[speaker_id],
        "utterance": utterance,
        "microphone": microphone,
        "audio_status": "empty" if signal is None else "available",
    }
    if transcript.is_file():
        metadata["transcript"] = transcript.read_text().strip()
    return Record(
        sources=(Source(name=microphone, signals=() if signal is None else (signal,)),),
        metadata={"source_record_id": record_id, "source_subject_id": speaker_id, **metadata},
    )


CONNECTOR = VctkConnector
