"""Readers for audio files at their original sample rates."""

from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.dataset import RegularAxis, Signal
from timenet.errors import TimeNetConnectorError
from timenet.types import InputModality, TimeSeriesSpec, ureg


def audio_signal(path: Path, *, name: str = "audio") -> Signal | None:
    """Audio samples are decoded on demand at the file's sampling rate.

    Returns:
        A float32 signal, or ``None`` for an empty recording. Multichannel samples
        have one value per channel at each step.

    Raises:
        TimeNetConnectorError: If the file contains no channels.
    """
    import soundfile as sf  # ruff: ignore[import-outside-top-level] - connector dependency

    info = sf.info(path)
    if info.channels <= 0:
        raise TimeNetConnectorError(f"audio file {path} has no channels")
    if info.frames == 0:
        return None
    shape = () if info.channels == 1 else (info.channels,)

    def load() -> pa.Array:
        values, rate = sf.read(path, dtype="float32", always_2d=bool(shape))
        if rate != info.samplerate or len(values) != info.frames:
            raise TimeNetConnectorError(f"audio file {path} changed after its header was read")
        return pa.FixedShapeTensorArray.from_numpy_ndarray(np.ascontiguousarray(values)) if shape else pa.array(values)

    return Signal.from_loader(
        name=name,
        n_values=info.frames,
        time_axis=RegularAxis.from_rate_hz(info.samplerate),
        spec=TimeSeriesSpec(
            spec_type=f"audio_{info.channels}ch",
            name="Audio waveform",
            dtype="float32",
            unit_value=ureg.dimensionless,
            modality=InputModality.AUDIO,
            value_shape=shape,
            dimension_names=("channel",) if shape else (),
        ),
        loader=load,
    )
