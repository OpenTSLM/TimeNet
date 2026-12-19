"""Load the pinned facts of the VerbalTS release from ``release.yaml``.

The models check the file once, when this module is imported. Each component config also owns
the rules of its window layout: how its channels are named and where its windows start.
"""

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
    """A split of the release. The value is the prefix of the split's file names."""

    TRAIN = "train"
    VALID = "valid"
    TEST = "test"

    @property
    def timenet_split(self) -> Split:
        """The TimeF split of the tasks from this split."""
        return _TIMENET_SPLITS[self]


_TIMENET_SPLITS = {
    VerbalTsSplit.TRAIN: Split.TRAIN,
    VerbalTsSplit.VALID: Split.VALIDATION,
    VerbalTsSplit.TEST: Split.TEST,
}


class SplitArray(Enum):
    """One of the three NPY files of a split. The value is the suffix of the file name."""

    VALUES = "ts"
    """Window values, shaped (windows, steps, channels)."""
    ATTRIBUTE_CODES = "attrs_idx"
    """Attribute codes, shaped (windows, attributes)."""
    CAPTIONS = "text_caps"
    """Captions, shaped (windows, captions per window)."""

    def file_name(self, split: VerbalTsSplit) -> str:
        """Return the name of this array's file in ``split``."""
        return f"{split.value}_{self.value}.npy"


META_FILE_NAME = "meta.json"
"""The component file that names the attribute columns and their option counts."""

COMPONENT_FILE_NAMES = frozenset(
    {META_FILE_NAME} | {array.file_name(split) for split in VerbalTsSplit for array in SplitArray}
)
"""The ten files of each component."""


class _ReleaseModel(BaseModel):
    """An immutable part of ``release.yaml``. Unknown fields are rejected."""

    model_config = ConfigDict(extra="forbid", frozen=True)


class PinnedDriveFile(_ReleaseModel):
    """A Google Drive file, pinned by its SHA-256 hash."""

    drive_id: str
    sha256: Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]

    def to_artifact(self, dest: Path) -> Artifact:
        """Return the download of this file to ``dest``."""
        return Artifact.from_google_drive(self.drive_id, dest, sha256=self.sha256)


class _AttributeBase(_ReleaseModel, ABC):
    """An attribute column: its annotation key, its description, and its value for each code."""

    key: str
    """Annotation key. Components that give the attribute the same meaning share it."""
    description: str
    """Description stored in the dataset schema."""

    _vocabulary_order: ClassVar[str]
    """How the vocabulary list relates to the codes, for the vocabulary annotation."""

    @property
    @abstractmethod
    def values_by_code(self) -> dict[int, str | int]:
        """The annotation value of each valid code, in the release's code order."""

    def annotations_by_code(self) -> dict[int, Annotation]:
        """Return a new annotation for each valid code. All windows with that code share it."""
        return {
            code: Annotation(key=self.key, value=value, description=self.description)
            for code, value in self.values_by_code.items()
        }

    def vocabulary_annotation(self, component_name: str) -> Annotation:
        """Return a dataset annotation that lists every value of this attribute as a string."""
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
    """An attribute whose codes index a list of labels. Code 0 is the first label."""

    labels: tuple[str | int, ...]

    _vocabulary_order: ClassVar[str] = ", so a value's index is its code"

    @property
    @override
    def values_by_code(self) -> dict[int, str | int]:
        return dict(enumerate(self.labels))

    @property
    def meta_option_count(self) -> int:
        """The option count that ``meta.json`` must state: one for each label."""
        return len(self.labels)


class CodedAttribute(_AttributeBase):
    """An attribute that keeps its integer codes as its values."""

    codes: tuple[int, ...]
    """The valid codes, in the release's order."""
    meta_option_count: NonNegativeInt
    """The option count that ``meta.json`` states. It can differ from the number of codes."""

    _vocabulary_order: ClassVar[str] = ". The values are the codes"

    @property
    @override
    def values_by_code(self) -> dict[int, str | int]:
        return {code: code for code in self.codes}


Attribute = LabeledAttribute | CodedAttribute


class SignalSpecConfig(_ReleaseModel):
    """The signal spec of a component's channels."""

    type: str
    name: str
    unit: str
    dtype: Literal["float64"]

    def to_time_series_spec(self) -> TimeSeriesSpec:
        """Return the TimeF spec."""
        return TimeSeriesSpec(spec_type=self.type, name=self.name, unit_value=ureg.Unit(self.unit), dtype=self.dtype)


class _AxisConfig(_ReleaseModel, ABC):
    """The time axis of a component's windows."""

    @abstractmethod
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        """Return the axis of a window that starts at ``start_step``."""


class OrdinalAxisConfig(_AxisConfig):
    """Steps in order, with no known cadence."""

    kind: Literal["ordinal"]

    @override
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        """Return an ordinal axis for a window that starts at step 0.

        Returns:
            An ordinal axis.

        Raises:
            TimeFFormatError: If the window starts at a later step. An ordinal axis has no cadence
                to place a later start on.
        """
        if start_step != 0:
            raise TimeFFormatError(f"a window on an ordinal axis cannot start at step {start_step}")
        return OrdinalAxis()


class RegularAxisConfig(_AxisConfig):
    """A constant cadence, given as the seconds from one step to the next."""

    kind: Literal["regular"]
    period_seconds: PositiveInt

    @override
    def time_axis_at_step(self, start_step: int) -> TimeAxis:
        return RegularAxis.from_rate_hz(Fraction(1, self.period_seconds)).at_index(start_step)


@dataclass(frozen=True)
class WindowPlacement:
    """The place of a window: the origin of its record and its first step on that timeline."""

    origin: TimeOrigin
    start_step: int


class _ComponentConfig(_ReleaseModel, ABC):
    """The release facts of one component and the rules of its window layout."""

    spec: SignalSpecConfig
    axis: Annotated[OrdinalAxisConfig | RegularAxisConfig, Field(discriminator="kind")]
    attributes: dict[str, Attribute]
    """Attributes by their ``meta.json`` name, in column order."""
    files: dict[str, PinnedDriveFile]
    """The pinned files by file name."""

    @model_validator(mode="after")
    def _check_every_file_is_pinned(self) -> Self:
        if set(self.files) != COMPONENT_FILE_NAMES:
            raise ValueError(f"files must pin {sorted(COMPONENT_FILE_NAMES)}, but pin {sorted(self.files)}")
        return self

    @property
    def meta_option_counts(self) -> list[tuple[str, int]]:
        """The attribute columns and option counts that ``meta.json`` must state, in column order."""
        return [(column, attribute.meta_option_count) for column, attribute in self.attributes.items()]

    @property
    @abstractmethod
    def channel_count(self) -> int:
        """The number of channels in each window."""

    @abstractmethod
    def channel_names_of_window(
        self, window_annotations: Mapping[str, Annotation], caption: str, window_id: str
    ) -> tuple[str, ...]:
        """Return the channel names of one window in array order.

        Args:
            window_annotations: The window's attribute annotations by ``meta.json`` column.
            caption: The window's first caption.
            window_id: The window's ID, for error messages.
        """

    @abstractmethod
    def place_windows(self, values: np.ndarray, codes: np.ndarray, source_name: str) -> tuple[WindowPlacement, ...]:
        """Return the place of each window of a split, in row order.

        Args:
            values: Window values, shaped (windows, steps, channels).
            codes: Attribute codes, shaped (windows, attributes).
            source_name: The name of the values file, for error messages.
        """


class IndependentWindowsConfig(_ComponentConfig):
    """A component whose windows have fixed channels and no known place on a shared timeline."""

    windows: Literal["independent"]
    channels: tuple[str, ...]
    """Channel names in array order."""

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
    """A component whose windows each hold one source variable and slide over its series.

    The windows of one variable overlap on a timeline of the split. The release gives no absolute
    time for that timeline.
    """

    windows: Literal["sliding"]
    variable: str
    """The attribute column that holds each window's variable. Its value names the one channel."""
    stride: PositiveInt
    """Steps from one window of a variable to the next."""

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
        """Name the one channel after the window's variable. The caption's first line must name it too.

        Returns:
            The variable, as the one channel name.

        Raises:
            TimeFFormatError: If the caption's first line names another variable.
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
        """Place the windows of each variable on one shared timeline of the split.

        A window starts at most one stride after the previous window of its variable. The last
        windows of a variable can start fewer steps later or repeat.

        Returns:
            One placement for each window, with the origin that all windows of the split share.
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
        """Return the largest shift up to one stride at which the window continues the previous one.

        Raises:
            TimeFFormatError: If no shift up to one stride lets the two windows overlap.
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
    """The pinned facts of the six VerbalTS components."""

    attributes: dict[str, Attribute]
    """Attribute definitions. The components share them through YAML aliases."""
    components: dict[str, ComponentConfig]
    """Component configs in the paper's order."""

    @classmethod
    def load_from_package(cls) -> Self:
        """Load ``release.yaml``, which ships next to this module."""
        path = Path(__file__).with_name("release.yaml")
        return cls.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))


RELEASE = VerbalTsRelease.load_from_package()
"""The pinned release that the connector converts."""
