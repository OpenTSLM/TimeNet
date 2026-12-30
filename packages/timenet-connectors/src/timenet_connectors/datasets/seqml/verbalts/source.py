"""Reads the NumPy arrays of the VerbalTS release and checks them against the expected layout."""

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from pydantic import BaseModel, ConfigDict, PositiveInt, ValidationError

from timenet.errors import TimeNetConnectorError
from timenet.types import Split
from timenet_connectors.datasets.seqml.verbalts.release import SPLITS, WEATHER, Component


# These are the exact encodings of -9999 in the pinned release. Each was checked
# against the same sample in the Jena roof station archives (see README.md).
_MISSING_WEATHER = {
    "wv": -138.92862523853114,
    "max. wv": -135.37130936841683,
    "CO2": -26.211379946124698,
    "max. PAR": -19.069248993790268,
    "SWDR": -47.76010606474163,
}


class _Metadata(BaseModel):
    model_config = ConfigDict(strict=True)

    attr_list: list[str]
    attr_n_ops: list[PositiveInt]
    final_split: dict[str, PositiveInt]


@dataclass(frozen=True)
class WindowArrays:
    """The values, attribute codes and captions of one split, indexed by the source row number."""

    values: np.ndarray
    codes: np.ndarray
    captions: np.ndarray

    @classmethod
    def read(cls, folder: Path, prefix: str, component: Component, size: int) -> "WindowArrays":
        """Memory-maps the three arrays and checks their dimensions and data types."""
        channels = 1 if component.single_variable else len(component.channels)
        return cls(
            _array(folder / f"{prefix}_ts.npy", (size, component.steps, channels), "float64"),
            _array(folder / f"{prefix}_attrs_idx.npy", (size, len(component.attributes)), "int64"),
            _array(folder / f"{prefix}_text_caps.npy", (size, component.captions), "str"),
        )

    def retained_rows(self, component: Component) -> np.ndarray:
        """Returns the source row numbers without the unusable and the repeated windows."""
        keep = np.ones(len(self.values), dtype=bool)
        if component == WEATHER:
            for name, marker in _MISSING_WEATHER.items():
                channel = self.values[:, :, component.channels.index(name)]
                keep &= ~(channel == marker).any(axis=1)
        elif component.single_variable:
            keep &= np.ptp(self.values[:, :, 0], axis=1) != 0
            # The last window per variable is repeated with the sentences in a different order.
            same_variable = self.codes[1:, 0] == self.codes[:-1, 0]
            repeated = (self.values[1:] == self.values[:-1]).all(axis=(1, 2))
            keep[1:] &= ~(same_variable & repeated)
        return np.flatnonzero(keep)


def _array(path: Path, shape: tuple[int, ...], dtype: str) -> np.ndarray:
    try:
        data = np.load(path, mmap_mode="r", allow_pickle=False)
    except (OSError, ValueError, EOFError) as error:
        raise TimeNetConnectorError(f"Cannot open {path}: {error}") from error
    matches = data.dtype.kind == "U" if dtype == "str" else data.dtype == dtype
    if data.shape != shape or not matches:
        raise TimeNetConnectorError(f"{path}: expected {dtype} {shape}, got {data.dtype} {data.shape}")
    if dtype == "float64" and not np.isfinite(data).all():
        raise TimeNetConnectorError(f"{path}: non-finite signal value")
    if dtype == "str" and any(not caption.strip() for caption in data.flat):
        raise TimeNetConnectorError(f"{path}: blank caption")
    return data


@dataclass(frozen=True)
class WeatherScale:
    """The mean and standard deviation of each Weather channel in the retained training windows."""

    mean: np.ndarray
    std: np.ndarray

    @classmethod
    def fit(cls, values: np.ndarray) -> "WeatherScale":
        """Calculates the mean and standard deviation of each channel.

        The release scaled each channel with statistics that include the missing readings.
        Standardizing with these values cancels that scaling.

        Returns:
            The per-channel training means and standard deviations.

        Raises:
            TimeNetConnectorError: If a channel has no usable variation.
        """
        std = values.std(axis=(0, 1))
        if not np.all(np.isfinite(std) & (std > 0)):
            raise TimeNetConnectorError("Weather training data has a constant channel or invalid scale")
        return cls(values.mean(axis=(0, 1)), std)


@dataclass(frozen=True)
class Partition:
    """The retained windows of one split, with their source row numbers and Weather scale."""

    prefix: str
    split: Split
    arrays: WindowArrays
    rows: np.ndarray
    scale: WeatherScale | None


def partitions(root: Path, component: Component) -> Iterator[Partition]:
    """Checks the metadata and attribute codes of a component and reads its three splits.

    Yields:
        The training partition followed by validation and test.

    Raises:
        TimeNetConnectorError: If the pinned layout or codes are invalid.
    """
    folder = root / component.name
    path = folder / "meta.json"
    try:
        meta = _Metadata.model_validate_json(path.read_bytes())
    except (OSError, ValidationError) as error:
        raise TimeNetConnectorError(f"Cannot read {path}: {error}") from error
    if (
        meta.attr_list != [attr.column for attr in component.attributes]
        or meta.attr_n_ops != [len(attr.labels) for attr in component.attributes]
        or meta.final_split.keys() != SPLITS.keys()
    ):
        raise TimeNetConnectorError(f"{path}: unexpected attribute columns, option counts or splits")
    scale = None
    for prefix, split in SPLITS.items():
        arrays = WindowArrays.read(folder, prefix, component, meta.final_split[prefix])
        rows = arrays.retained_rows(component)
        if not rows.size:
            raise TimeNetConnectorError(f"{folder}/{prefix}: no usable windows")
        for index, attribute in enumerate(component.attributes):
            codes = arrays.codes[:, index]
            invalid = (codes < 0) | (codes >= len(attribute.labels))
            # The source assigns -1 to some constant ETTm1 windows, which are excluded.
            if component.name == "ETTm1" and attribute.column == "season":
                invalid &= ~((codes == -1) & (np.ptp(arrays.values[:, :, 0], axis=1) == 0))
            if invalid.any():
                row = int(np.flatnonzero(invalid)[0])
                raise TimeNetConnectorError(
                    f"{folder}/{prefix} row {row}: unknown {attribute.column} code {codes[row]}"
                )
        if component == WEATHER and split == Split.TRAIN:
            scale = WeatherScale.fit(arrays.values[rows])
        yield Partition(prefix, split, arrays, rows, scale)
