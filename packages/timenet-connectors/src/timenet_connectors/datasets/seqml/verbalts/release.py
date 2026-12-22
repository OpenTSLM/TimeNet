"""Pinned files, attributes, and window layouts from the packaged ``release.yaml``."""

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from pathlib import Path
from typing import Annotated, ClassVar, Literal, Self

import numpy as np
from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt, StringConstraints, model_validator
from typing_extensions import override
import yaml

from timenet.dataset.axis import OrdinalAxis, RegularAxis, TimeAxis
from timenet.errors import TimeFFormatError
from timenet.types import Annotation, Split, TimeOrigin, TimeSeriesSpec, read_value, ureg
from timenet_connectors.download import Artifact


class VerbalTsSplit(Enum):
    """Source splits identified by the prefix in their file names."""

    TRAIN = "train"
    VALID = "valid"
    TEST = "test"

    @property
    def timenet_split(self) -> Split:
        """The split assigned to TimeF tasks from this source split."""
        return _TIMENET_SPLITS[self]


_TIMENET_SPLITS = {
    VerbalTsSplit.TRAIN: Split.TRAIN,
    VerbalTsSplit.VALID: Split.VALIDATION,
    VerbalTsSplit.TEST: Split.TEST,
}


class SplitArray(Enum):
    """Array roles identified by the suffix in the file name."""

    VALUES = "ts"
    """The sample array with shape ``(windows, steps, channels)``."""
    ATTRIBUTE_CODES = "attrs_idx"
    """The attribute-code array with shape ``(windows, attributes)``."""
    CAPTIONS = "text_caps"
    """The text array with shape ``(windows, captions per window)``."""

    def file_name(self, split: VerbalTsSplit) -> str:
        """The source file name is formed from the split and array role."""
        return f"{split.value}_{self.value}.npy"


META_FILE_NAME = "meta.json"
"""The source file with attribute column names and option counts."""

COMPONENT_FILE_NAMES = frozenset(
    {META_FILE_NAME} | {array.file_name(split) for split in VerbalTsSplit for array in SplitArray}
)
"""The ten expected file names for each component."""


class _ReleaseModel(BaseModel):
    """A validated, immutable section of ``release.yaml``."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class PinnedDriveFile(_ReleaseModel):
    """A Google Drive file ID and the SHA-256 checksum expected after download."""

    drive_id: str
    sha256: Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]

    def to_artifact(self, dest: Path) -> Artifact:
        """A download is specified by its Drive ID, checksum, and destination."""
        return Artifact.from_google_drive(self.drive_id, dest, sha256=self.sha256)


class _AttributeBase(_ReleaseModel, ABC):
    """An annotation definition and its mapping from source codes to values."""

    key: str
    """The annotation key shared by components that use the same attribute."""
    description: str
    """The description used for the annotation in the dataset schema."""

    _vocabulary_order: ClassVar[str]
    """How code order is described in the vocabulary annotation."""

    @property
    @abstractmethod
    def values_by_code(self) -> dict[int, str | int]:
        """Annotation values keyed by their source codes in release order."""

    def annotations_by_code(self) -> dict[int, Annotation]:
        """One shared annotation is created for each valid code."""
        return {
            code: Annotation(key=self.key, value=value, description=self.description)
            for code, value in self.values_by_code.items()
        }

    def vocabulary_annotation(self, component_name: str) -> Annotation:
        """Allowed values are listed as text in a dataset-level annotation."""
        return Annotation(
            key=f"{component_name.lower()}_{self.key}_labels",
            value=[str(value) for value in self.values_by_code.values()],
            description=(
                f"Every value the {self.key!r} annotation takes on {component_name} windows, in the "
                f"release's code order{self._vocabulary_order}. Includes values no window carries. "
                f"An integer value is spelled out as a string here."
            ),
        )


class LabeledAttribute(_AttributeBase):
    """Integer codes used as zero-based indices into a label list."""

    labels: tuple[str | int, ...]

    _vocabulary_order: ClassVar[str] = ", so a value's index is its code"

    @property
    @override
    def values_by_code(self) -> dict[int, str | int]:
        return dict(enumerate(self.labels))

    @property
    def meta_option_count(self) -> int:
        """The number of labels expected in the source metadata."""
        return len(self.labels)


class CodedAttribute(_AttributeBase):
    """Integer codes kept as the annotation values."""

    codes: tuple[int, ...]
    """Allowed integer codes in source order."""
    meta_option_count: NonNegativeInt
    """The option count declared in ``meta.json`` for this attribute."""

    _vocabulary_order: ClassVar[str] = ". The values are the codes"

    @property
    @override
    def values_by_code(self) -> dict[int, str | int]:
        return {code: code for code in self.codes}


Attribute = LabeledAttribute | CodedAttribute


class SignalSpecConfig(_ReleaseModel):
    """The signal type, units, and value type for a component's channels."""

    type: str
    name: str
    unit: str
    dtype: Literal["float64"]

    def to_time_series_spec(self) -> TimeSeriesSpec:
        """The signal specification is constructed from the component settings."""
        return TimeSeriesSpec(spec_type=self.type, name=self.name, unit_value=ureg.Unit(self.unit), dtype=self.dtype)


class _AxisConfig(_ReleaseModel, ABC):
    """The time axis used by windows from a component."""

    @abstractmethod
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        """The axis is placed at the window's starting sample."""


class OrdinalAxisConfig(_AxisConfig):
    """A sample index axis for independent windows."""

    kind: Literal["ordinal"]

    @override
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        """An ordinal axis is used for windows that start at step zero.

        Returns:
            The ordinal axis for the window.

        Raises:
            TimeFFormatError: If the window starts at a later step.
        """
        if start_step != 0:
            raise TimeFFormatError(f"a window on an ordinal axis cannot start at step {start_step}")
        return OrdinalAxis()


class RegularAxisConfig(_AxisConfig):
    """A regular sampling interval specified in seconds per step."""

    kind: Literal["regular"]
    period_seconds: PositiveInt

    @override
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        return RegularAxis.from_rate_hz(Fraction(1, self.period_seconds)).at_index(start_step)


@dataclass(frozen=True)
class WindowPlacement:
    """The time origin and first sample index of a window."""

    origin: TimeOrigin
    start_step: int


class _ComponentConfig(_ReleaseModel, ABC):
    """The file definitions and window layout for one source component."""

    spec: SignalSpecConfig
    axis: Annotated[OrdinalAxisConfig | RegularAxisConfig, Field(discriminator="kind")]
    attributes: dict[str, Attribute]
    """Attributes keyed by ``meta.json`` column name, in source order."""
    files: dict[str, PinnedDriveFile]
    """The pinned downloads keyed by file name."""

    @model_validator(mode="after")
    def _check_every_file_is_pinned(self) -> Self:
        if set(self.files) != COMPONENT_FILE_NAMES:
            raise ValueError(f"files must pin {sorted(COMPONENT_FILE_NAMES)}, but pin {sorted(self.files)}")
        return self

    @property
    def meta_option_counts(self) -> list[tuple[str, int]]:
        """The ordered column names and option counts expected in ``meta.json``."""
        return [(column, attribute.meta_option_count) for column, attribute in self.attributes.items()]

    @property
    @abstractmethod
    def channel_count(self) -> int:
        """The expected channel count per window."""

    @abstractmethod
    def channel_names_of_window(
        self, window_annotations: Mapping[str, Annotation], caption: str, window_id: str
    ) -> tuple[str, ...]:
        """Names are supplied in the order of the channels in the values array.

        Args:
            window_annotations: Annotations keyed by ``meta.json`` column name.
            caption: The first caption for the window.
            window_id: The ID used to locate the window in error messages.
        """

    @abstractmethod
    def place_windows(self, values: np.ndarray, codes: np.ndarray, source_name: str) -> tuple[WindowPlacement, ...]:
        """Window origins and starting steps are supplied in source row order.

        Args:
            values: The sample array with shape ``(windows, steps, channels)``.
            codes: The attribute array with shape ``(windows, attributes)``.
            source_name: The file name used in error messages.
        """


class IndependentWindowsConfig(_ComponentConfig):
    """Windows with fixed channel names and independent time origins."""

    windows: Literal["independent"]
    channels: tuple[str, ...]
    """The channel names in the order stored in the array."""

    @property
    @override
    def channel_count(self) -> int:
        return len(self.channels)

    @override
    def channel_names_of_window(
        self, window_annotations: Mapping[str, Annotation], caption: str, window_id: str
    ) -> tuple[str, ...]:
        return self.channels

    @override
    def place_windows(self, values: np.ndarray, codes: np.ndarray, source_name: str) -> tuple[WindowPlacement, ...]:
        return tuple(WindowPlacement(origin=TimeOrigin(), start_step=0) for _ in range(len(values)))


class SlidingWindowsConfig(_ComponentConfig):
    """Overlapping windows of individual variables on a shared timeline for each split.

    Window positions are expressed relative to that split's origin.
    """

    windows: Literal["sliding"]
    variable: str
    """The attribute column whose value is used as the channel name."""
    stride: PositiveInt
    """The usual separation between consecutive windows of a variable, measured in samples."""

    @model_validator(mode="after")
    def _check_variable_is_an_attribute(self) -> Self:
        if self.variable not in self.attributes:
            raise ValueError(f"variable {self.variable!r} is not one of the attributes {list(self.attributes)}")
        return self

    @property
    @override
    def channel_count(self) -> int:
        return 1

    @override
    def channel_names_of_window(
        self, window_annotations: Mapping[str, Annotation], caption: str, window_id: str
    ) -> tuple[str, ...]:
        """The channel is named from the variable code and checked against the first caption line.

        Returns:
            A tuple containing the variable name.

        Raises:
            TimeFFormatError: If the first caption line does not name that variable.
        """
        variable = str(read_value(window_annotations[self.variable].value))
        first_line = caption.split("\n", 1)[0]
        if not first_line.endswith(f" {variable}."):
            raise TimeFFormatError(
                f"{window_id} carries the variable {variable!r}, but its caption opens with {first_line!r}"
            )
        return (variable,)

    @override
    def place_windows(self, values: np.ndarray, codes: np.ndarray, source_name: str) -> tuple[WindowPlacement, ...]:
        """Windows are aligned by matching the overlap with the previous window of the variable.

        Returns:
            Window positions in source row order, with a shared origin for the split.
        """
        split_origin = TimeOrigin()
        variable_column = list(self.attributes).index(self.variable)
        previous_by_variable: dict[int, tuple[int, int]] = {}  # variable code -> (row, start step)
        placements: list[WindowPlacement] = []
        for row, variable in enumerate(codes[:, variable_column].tolist()):
            start_step = 0
            if variable in previous_by_variable:
                previous_row, previous_start_step = previous_by_variable[variable]
                start_step = previous_start_step + self._shift_from_previous_window(
                    values, previous_row, row, source_name
                )
            previous_by_variable[variable] = (row, start_step)
            placements.append(WindowPlacement(origin=split_origin, start_step=start_step))
        return tuple(placements)

    def _shift_from_previous_window(self, values: np.ndarray, previous_row: int, row: int, source_name: str) -> int:
        """The largest matching shift up to one stride is selected, including zero for repeats.

        Returns:
            The number of steps between the window starts.

        Raises:
            TimeFFormatError: If no shift produces an exact overlap.
        """
        n_steps = values.shape[1]
        for shift in range(self.stride, -1, -1):
            if np.array_equal(values[row, : n_steps - shift], values[previous_row, shift:]):
                return shift
        raise TimeFFormatError(
            f"{source_name}: window {row} does not continue window {previous_row} of the same variable "
            f"by any shift of up to {self.stride} steps"
        )


ComponentConfig = Annotated[IndependentWindowsConfig | SlidingWindowsConfig, Field(discriminator="windows")]


class VerbalTsRelease(_ReleaseModel):
    """Validated file and attribute definitions for the six VerbalTS components."""

    attributes: dict[str, Attribute]
    """Named attribute definitions that can be shared across components."""
    components: dict[str, ComponentConfig]
    """Component configurations in the order used in the paper."""

    @classmethod
    def load_from_package(cls) -> Self:
        """The packaged ``release.yaml`` is read and validated."""
        path = Path(__file__).with_name("release.yaml")
        return cls.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))


RELEASE = VerbalTsRelease.load_from_package()
"""The validated release definition used by the connector."""
