"""TimeF conversion for the continuous HARESPOD release."""

import asyncio
from functools import partial
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import IrregularAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.download import Artifact, download_files
from timenet_connectors.time_axes import axis_for_offsets


URL = "https://ndownloader.figshare.com/files/40408430"
SHA256 = "c4d52694fe8ee2c35e65e2e89d546cea63cf30caf569d661e4281f9d950ad419"
CHANNELS = ("rsp", "hr", "spo", "spv", "prt")


class HarespodConnector(BaseConnector[Path]):
    """All five published channels are included for the 15 continuous recordings."""

    def download(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use]
        """The continuous-data archive is verified by checksum and extracted.

        Returns:
            The extracted ««Data_Cons»» directory.
        """
        import py7zr  # ruff: ignore[import-outside-top-level] - connector dependency  # ty: ignore[unresolved-import] - connector dependency

        archive_path = cache_dir / "Data_Cons.7z"
        marker = cache_dir / f".{SHA256}.extracted"
        if not marker.exists():
            asyncio.run(download_files([Artifact(URL, archive_path, sha256=SHA256)]))
            with py7zr.SevenZipFile(archive_path) as archive:
                archive.extractall(cache_dir)
            marker.touch()
        return cache_dir / "Data_Cons"

    def convert(self, root: Path) -> TimeFDataset:
        """The original normalized values, channel timestamps, and experiment notes are preserved.

        Returns:
            The dataset of continuous participant recordings.

        Raises:
            TimeNetConnectorError: If no subjects are found or channel timestamps are invalid.
        """
        subjects = sorted(path for path in root.iterdir() if path.is_dir() and not path.name.startswith("."))
        if not subjects:
            raise TimeNetConnectorError("HARESPOD continuous release contains no subjects")
        dataset = TimeFDataset(metadata=self.metadata())
        for subject in subjects:
            dataset.add_record(record=_record(subject))
        return dataset


def _read_timestamps(path: Path) -> np.ndarray:
    """Local timestamps are read at microsecond precision.

    Returns:
        A NumPy datetime array in sample order.

    Raises:
        TimeNetConnectorError: If timestamps are missing, invalid, or not strictly increasing.
    """
    import pandas as pd  # ruff: ignore[import-outside-top-level] - connector dependency

    try:
        column = pd.read_csv(path, header=None, usecols=[0], skip_blank_lines=False)[0]
        times = pd.to_datetime(column).to_numpy(dtype="datetime64[us]")
    except ValueError as error:
        raise TimeNetConnectorError(f"Invalid HARESPOD timestamps in {path}") from error
    if len(times) == 0 or np.isnat(times).any() or np.any(np.diff(times.astype(np.int64)) <= 0):
        raise TimeNetConnectorError(f"HARESPOD {path} has empty, missing, or unordered timestamps")
    return times


def _record(subject: Path) -> Record:
    """Each participant's channels are aligned to a common start time."""
    paths = {channel: subject / f"{channel}_5cut.csv" for channel in CHANNELS}
    times = {channel: _read_timestamps(path) for channel, path in paths.items()}
    origin = min(values[0] for values in times.values())
    record_id = f"harespod-{subject.name}"
    signals = []
    for channel, path in paths.items():
        offsets = (times[channel] - origin).astype("timedelta64[us]").astype(np.int64)
        signals.append(_channel_signal(channel, path, offsets))
    return Record(
        sources=(Source(name="Continuous recording", signals=tuple(signals)),),
        metadata={
            "source_record_id": record_id,
            "source_subject_id": subject.name,
            "recording_start_local": str(origin),
            "key_timestamps": (subject / "key_timestamp.txt").read_text(),
        },
    )


def _channel_signal(channel: str, path: Path, offsets: np.ndarray) -> Signal:
    """Samples for one channel are loaded when requested."""
    axis = axis_for_offsets(offsets)
    return Signal.from_loader(
        name=channel,
        n_values=len(offsets),
        time_axis=axis,
        time_offsets_loader=partial(pa.array, offsets) if isinstance(axis, IrregularAxis) else None,
        spec=TimeSeriesSpec(
            spec_type=f"harespod_{channel}",
            name=f"HARESPOD {channel} (released scale)",
            dtype="float64",
            unit_value=ureg.dimensionless,
        ),
        loader=partial(_values, path),
    )


def _values(path: Path) -> pa.Array:
    import pandas as pd  # ruff: ignore[import-outside-top-level] - connector dependency

    values = pd.read_csv(path, header=None, usecols=[1], skip_blank_lines=False)[1].to_numpy(dtype=np.float64)
    if not np.isfinite(values).all():
        raise TimeNetConnectorError(f"HARESPOD {path} contains non-finite values")
    return pa.array(values)


CONNECTOR = HarespodConnector
