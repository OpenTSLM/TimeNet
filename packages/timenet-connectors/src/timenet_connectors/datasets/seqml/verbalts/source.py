"""Read the downloaded files of one VerbalTS component."""

from collections.abc import Callable
from dataclasses import dataclass
import functools
from pathlib import Path
from typing import Self

import numpy as np
import pyarrow as pa
from pydantic import BaseModel, ConfigDict, NonNegativeInt, ValidationError, model_validator

from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.seqml.verbalts.release import (
    META_FILE_NAME,
    RELEASE,
    ComponentConfig,
    SplitArray,
    VerbalTsSplit,
)
from timenet_connectors.download import Artifact


_VALUES_DIMS = 3
_TABLE_DIMS = 2


class VerbalTsMeta(BaseModel):
    """The attribute columns and option counts that a component's ``meta.json`` states."""

    model_config = ConfigDict(frozen=True)

    attr_list: tuple[str, ...]
    attr_n_ops: tuple[NonNegativeInt, ...]

    @model_validator(mode="after")
    def _check_one_count_per_attribute(self) -> Self:
        if len(self.attr_list) != len(self.attr_n_ops):
            raise ValueError(f"{len(self.attr_list)} attributes have {len(self.attr_n_ops)} option counts")
        return self

    @property
    def option_counts(self) -> list[tuple[str, int]]:
        """The attribute columns and their option counts, in column order."""
        return list(zip(self.attr_list, self.attr_n_ops, strict=True))


@dataclass(frozen=True)
class SplitArrays:
    """The memory-mapped arrays of one split. All three hold the same windows in the same order."""

    values: np.ndarray
    """Window values, shaped (windows, steps, channels)."""
    codes: np.ndarray
    """Attribute codes, shaped (windows, attributes)."""
    captions: np.ndarray
    """Captions, shaped (windows, captions per window)."""

    @property
    def n_steps(self) -> int:
        """The number of steps in each window."""
        return self.values.shape[1]

    def channel_values_loader(self, row: int, channel: int) -> Callable[[], pa.Array]:
        """Return a loader that reads one channel of one window when it is called."""
        return functools.partial(_read_channel_values, self.values, row, channel)


def _read_channel_values(values: np.ndarray, row: int, channel: int) -> pa.Array:
    """Read one channel of one window into an Arrow array."""
    return pa.array(np.ascontiguousarray(values[row, :, channel]))


@dataclass(frozen=True)
class VerbalTsComponent:
    """One component of the release and the folder that holds its downloaded files."""

    name: str
    config: ComponentConfig
    folder: Path

    @classmethod
    def from_release(cls, name: str, folder: Path) -> Self:
        """Return the component ``name`` of the pinned release, with its files in ``folder``."""
        return cls(name=name, config=RELEASE.components[name], folder=folder)

    def pinned_artifacts(self) -> list[Artifact]:
        """Return the downloads of this component's pinned files."""
        return [pin.to_artifact(self.folder / file_name) for file_name, pin in self.config.files.items()]

    def source_record_id(self, split: VerbalTsSplit, row: int) -> str:
        """Return the ID of a window. The row number is padded, so that IDs sort in source order."""
        return f"verbalts-{self.name}-{split.value}-{row:05d}"

    def file_label(self, file_name: str) -> str:
        """Return the component and file name, for error messages."""
        return f"{self.name}/{file_name}"

    def check_meta_matches_release(self) -> None:
        """Check that ``meta.json`` states the attribute columns and option counts of ``release.yaml``.

        Raises:
            TimeFFormatError: If ``meta.json`` cannot be read, or it states other columns or counts.
        """
        label = self.file_label(META_FILE_NAME)
        try:
            meta = VerbalTsMeta.model_validate_json((self.folder / META_FILE_NAME).read_bytes())
        except ValidationError as error:
            raise TimeFFormatError(f"{label} cannot be read: {error}") from error
        expected = self.config.meta_option_counts
        if meta.option_counts != expected:
            raise TimeFFormatError(
                f"{label} states the option counts {meta.option_counts}, but release.yaml expects {expected}"
            )

    def open_split(self, split: VerbalTsSplit) -> SplitArrays:
        """Memory-map the three arrays of a split, and check their shapes against each other and the release.

        Returns:
            The mapped arrays.

        Raises:
            TimeFFormatError: If an array has another shape or type than the release defines.
        """
        values_label = self.file_label(SplitArray.VALUES.file_name(split))
        values = self._map_array(split, SplitArray.VALUES)
        codes = self._map_array(split, SplitArray.ATTRIBUTE_CODES)
        captions = self._map_array(split, SplitArray.CAPTIONS)
        if values.ndim != _VALUES_DIMS or values.dtype != np.float64:
            raise TimeFFormatError(
                f"{values_label} holds {values.dtype} values shaped {values.shape}, but the release stores "
                f"float64 values shaped (windows, steps, channels)"
            )
        n_windows, _, n_channels = values.shape
        if n_channels != self.config.channel_count:
            raise TimeFFormatError(
                f"{values_label} holds {n_channels} channels per window, but the release names "
                f"{self.config.channel_count}"
            )
        expected_codes_shape = (n_windows, len(self.config.attributes))
        if codes.shape != expected_codes_shape:
            raise TimeFFormatError(
                f"{self.file_label(SplitArray.ATTRIBUTE_CODES.file_name(split))} is shaped {codes.shape}, "
                f"but its values and release.yaml give {expected_codes_shape}"
            )
        if captions.ndim != _TABLE_DIMS or captions.shape[0] != n_windows:
            raise TimeFFormatError(
                f"{self.file_label(SplitArray.CAPTIONS.file_name(split))} is shaped {captions.shape}, but "
                f"its values give ({n_windows}, captions per window)"
            )
        return SplitArrays(values=values, codes=codes, captions=captions)

    def _map_array(self, split: VerbalTsSplit, array: SplitArray) -> np.ndarray:
        """Memory-map one array of a split."""
        return np.load(self.folder / array.file_name(split), mmap_mode="r")


def components_in(cache_dir: Path) -> list[VerbalTsComponent]:
    """Return every component of the release in the paper's order, with its files under ``cache_dir``."""
    return [VerbalTsComponent.from_release(name, cache_dir / name) for name in RELEASE.components]
