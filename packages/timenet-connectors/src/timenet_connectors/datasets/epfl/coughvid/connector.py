"""TimeF conversion for the public COUGHVID v3 release."""

import asyncio
import csv
from pathlib import Path
from typing import TYPE_CHECKING
from uuid import UUID

import numpy as np
import pyarrow as pa
from pydantic import BaseModel, ConfigDict

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import InputModality, TimeSeriesSpec, ureg
from timenet.values_backends import ValuesBackend
from timenet_connectors.download import ensure_archive, find_dir_containing


if TYPE_CHECKING:
    from av.audio.layout import AudioLayout  # ty: ignore[unresolved-import] - connector dependency


URL = "https://zenodo.org/api/records/7024894/files/public_dataset_v3.zip/content"
SHA256 = "37544c58ac5a7d79cb68af56fb3d0a690773b100bef8a03aac96570086fea335"
# Zenodo refuses requests with the default client name of the HTTP library.
REQUEST_HEADERS = {"User-Agent": "timenet-connectors"}


class RecordingMetadata(BaseModel):
    """The published recording ID and metadata, including participant and expert labels."""

    model_config = ConfigDict(extra="allow")
    uuid: UUID


class CoughvidConnector(BaseConnector[Path]):
    """Recording metadata is retained even when the audio is unavailable."""

    values_backend = ValuesBackend.ZARR

    def download(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """The public v3 archive is verified by checksum and extracted.

        Returns:
            The directory that holds the audio files and compiled metadata.
        """
        root = asyncio.run(
            ensure_archive(URL, cache_dir, filename="public_dataset_v3.zip", sha256=SHA256, headers=REQUEST_HEADERS)
        )
        return find_dir_containing(root, "metadata_compiled.csv")

    def convert(self, root: Path) -> TimeFDataset:
        """Samples are decoded on demand at their original rate.

        Unavailable audio is identified by its status in the record metadata.

        Returns:
            The public dataset with a record for each recording ID.

        Raises:
            TimeNetConnectorError: If a recording ID is repeated or a recording has no metadata.
        """
        audio_paths: dict[str, Path] = {}
        for path in root.iterdir():
            if path.suffix not in {".webm", ".ogg", ".wav"}:
                continue
            if path.stem in audio_paths:
                raise TimeNetConnectorError(f"COUGHVID {path.stem} has multiple original audio files")
            audio_paths[path.stem] = path
        dataset = TimeFDataset(metadata=self.metadata())
        seen: set[UUID] = set()
        with (root / "metadata_compiled.csv").open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                entry = RecordingMetadata.model_validate(row)
                if entry.uuid in seen:
                    raise TimeNetConnectorError(f"COUGHVID has multiple metadata rows for {entry.uuid}")
                seen.add(entry.uuid)
                dataset.add_record(record=_record(entry, audio_paths.pop(str(entry.uuid), None)))
        if audio_paths:
            raise TimeNetConnectorError(f"COUGHVID recording {min(audio_paths)} has no metadata")
        if not seen:
            raise TimeNetConnectorError("COUGHVID contains no recording metadata")
        return dataset


def _record(entry: RecordingMetadata, path: Path | None) -> Record:
    """The audio status is recorded alongside the released metadata."""
    import av  # ruff: ignore[import-outside-top-level] - connector dependency  # ty: ignore[unresolved-import] - connector dependency

    record_id = f"coughvid-{entry.uuid}"
    fields = entry.model_dump(mode="json")
    signal = None
    fields["audio_status"] = "missing"
    if path is not None:
        fields["filename"] = path.name
        try:
            signal = _audio(path)
            fields["audio_status"] = "empty" if signal is None else "available"
        except av.error.FFmpegError as error:
            fields.update(audio_status="undecodable", audio_error=str(error))
    return Record(
        sources=(Source(name="Original recording", signals=() if signal is None else (signal,)),),
        metadata={**fields, "source_record_id": record_id},
    )


def _audio(path: Path) -> Signal | None:
    import av  # ruff: ignore[import-outside-top-level] - connector dependency  # ty: ignore[unresolved-import] - connector dependency

    # Compressed containers do not reliably expose an exact decoded sample count. Count frame
    # lengths without creating sample arrays; the lazy loader decodes values only when requested.
    with av.open(str(path)) as container:
        stream = container.streams.audio[0]
        rate, layout = stream.codec_context.sample_rate, stream.codec_context.layout
        channels = len(layout.channels)
        count = sum(frame.samples for frame in container.decode(audio=0))
    if count == 0:
        return None

    def load() -> pa.Array:
        values = _decode_samples(path, layout, rate)
        if len(values) != count:
            raise TimeNetConnectorError(f"COUGHVID recording {path} changed after its sample count was read")
        return (
            pa.array(values[:, 0])
            if channels == 1
            else pa.FixedShapeTensorArray.from_numpy_ndarray(np.ascontiguousarray(values))
        )

    return Signal.from_loader(
        name="audio",
        n_values=count,
        time_axis=RegularAxis.from_rate_hz(rate),
        spec=TimeSeriesSpec(
            spec_type=f"audio_{channels}ch",
            name="Audio waveform",
            dtype="float32",
            unit_value=ureg.dimensionless,
            modality=InputModality.AUDIO,
            value_shape=() if channels == 1 else (channels,),
            dimension_names=() if channels == 1 else ("channel",),
        ),
        loader=load,
    )


def _decode_samples(path: Path, layout: "AudioLayout", rate: int) -> np.ndarray:
    """Audio samples are returned as rows with one column per channel."""
    import av  # ruff: ignore[import-outside-top-level] - connector dependency  # ty: ignore[unresolved-import] - connector dependency

    with av.open(str(path)) as container:
        converter = av.AudioResampler(format="fltp", layout=layout, rate=rate)
        chunks = []
        for frame in container.decode(audio=0):
            for converted in converter.resample(frame):
                chunks.append(converted.to_ndarray())
        chunks.extend(frame.to_ndarray() for frame in converter.resample(None))
    return np.concatenate(chunks, axis=1).T


CONNECTOR = CoughvidConnector
