"""Reproducible recordings and addressed descriptions for six alignment families."""

from dataclasses import dataclass
from decimal import Decimal
from functools import partial
from typing import ClassVar, Literal

import numpy as np
import pyarrow as pa

from timenet.dataset import OrdinalAxis, Record, Signal, Source
from timenet.types import MissingReason, MissingValues, Split, TimeSeriesSpec, ureg
from timenet_connectors.alignment.references import (
    AlignmentFamily,
    AlignmentReference,
    ReferencedValue,
    SourcePosition,
)


SYNTHETIC_FAMILIES = tuple(family for family in AlignmentFamily if family is not AlignmentFamily.M4)
_SPLIT_SEEDS = {Split.TRAIN: 11, Split.VALIDATION: 23, Split.TEST: 37}
_EDIT_SLOT = 4
_STANDARD_SLOTS = 5
_ALWAYS_OBSERVED = 4
_MISSING_PROBABILITY = 0.1
_SPEC = TimeSeriesSpec(
    spec_type="alignment_number",
    name="Synthetic numeric observation",
    unit_value=ureg.dimensionless,
    dtype="float64",
    missing=MissingValues(reason=MissingReason.NOT_RECORDED, description="Deliberately unobserved synthetic position"),
)


@dataclass(frozen=True)
class SyntheticRecording:
    """A bounded-memory recipe for one recording and its related counterfactual."""

    family: AlignmentFamily
    split: Split
    index: int

    @property
    def group_index(self) -> int:
        """Share a seed only between a designated original and edited example."""
        return self.index - 1 if self.is_edit else self.index

    @property
    def is_edit(self) -> bool:
        """Whether this example edits the preceding recording."""
        return self.index % 5 == _EDIT_SLOT

    @property
    def group_id(self) -> str:
        """Identify the indivisible split group of related examples."""
        return f"{self.split.value}/{self.family.value}/{self.group_index}"

    def rng(self, purpose: int) -> np.random.Generator:
        """Use independent streams for values, shape and address selection."""
        seed = np.random.SeedSequence(
            [20261129, _SPLIT_SEEDS[self.split], SYNTHETIC_FAMILIES.index(self.family), self.group_index, purpose]
        )
        return np.random.default_rng(seed)

    def shape(self) -> tuple[int, int]:
        """Choose channel count and length without materializing any values."""
        if self.family is AlignmentFamily.SCALAR:
            return 1, 1
        rng = self.rng(0)
        channels = int(rng.integers(2, 7)) if self.family is AlignmentFamily.CHANNELS else 1
        length = int(rng.integers(4, 65))
        if self.difficulty == "long":
            length = int(rng.integers(65, 257))
        if self.difficulty == "many_channels":
            channels = int(rng.integers(7, 13))
        return channels, length

    @property
    def difficulty(self) -> Literal["standard", "long", "many_channels", "numeric_range"]:
        """Reserve half the synthetic test groups for held-out difficulty slices."""
        if self.split is not Split.TEST or self.group_index % 10 < _STANDARD_SLOTS:
            return "standard"
        if self.family is AlignmentFamily.SCALAR:
            return "numeric_range"
        choices: tuple[Literal["long", "many_channels", "numeric_range"], ...] = (
            "long",
            "many_channels",
            "numeric_range",
        )
        return choices[(self.group_index // 10) % len(choices)]

    def requested_positions(self) -> tuple[SourcePosition, ...]:
        """Select output addresses before drawing observations."""
        channels, length = self.shape()
        rng = self.rng(1)
        if self.family in {AlignmentFamily.SCALAR, AlignmentFamily.FORWARD}:
            pairs = [(0, index) for index in range(length)]
        elif self.family is AlignmentFamily.REORDERED:
            indices = list(range(length - 1, -1, -1))
            if self.group_index % 2:
                rng.shuffle(indices)
            pairs = [(0, index) for index in indices]
        elif self.family is AlignmentFamily.CHANNELS:
            pool = rng.choice(channels * length, size=min(12, channels * length), replace=False)
            pairs = [(int(position) // length, int(position) % length) for position in pool]
        else:
            count = min(length, int(rng.integers(1, 9)))
            if self.group_index % 2:
                start = int(rng.integers(0, length - count + 1))
                indices = list(range(start, start + count))
            else:
                indices = [int(index) for index in rng.choice(length, size=count, replace=False)]
            pairs = [(0, index) for index in indices]
        return tuple(SourcePosition(channel=f"channel_{channel}", index=index) for channel, index in pairs)

    def edited_position(self) -> SourcePosition:
        """Choose a requested or irrelevant position deterministically."""
        requested = self.requested_positions()
        requested_set = frozenset(requested)
        channels, length = self.shape()
        if self.group_index % 2 and self.family is not AlignmentFamily.FACTS:
            for channel in range(channels):
                for index in range(length):
                    position = SourcePosition(channel=f"channel_{channel}", index=index)
                    if position not in requested_set:
                        return position
        return requested[0]

    def channel_values(self, channel: int) -> pa.Array:
        """Materialize exactly one deterministic channel, retaining explicit nulls."""
        _, length = self.shape()
        rng = self.rng(100 + channel)
        bound = 10000 if self.difficulty == "numeric_range" else 100
        denominator = 2 ** int(rng.integers(0, 8))
        values = rng.integers(-bound, bound + 1, size=length).astype(np.float64) / denominator
        if self.family is AlignmentFamily.SCALAR and length == 1:
            # An invertible integer mapping avoids duplicate scalar inputs across splits.
            identifier = self.group_index + _SPLIT_SEEDS[self.split] * 100000
            numerator = (identifier * 104729) % (2**24) - 2**23
            values[0] = numerator / 128
            if self.difficulty == "numeric_range":
                values[0] += np.copysign(1000000, values[0])
        if length >= _ALWAYS_OBSERVED and self.group_index % 7 == 0:
            values[2] = values[0]
            values[3] = values[0] + 1 / 128
        mask = np.zeros(length, dtype=bool)
        if length > _ALWAYS_OBSERVED and self.group_index % 10 == 0:
            mask[_ALWAYS_OBSERVED:] = rng.random(length - _ALWAYS_OBSERVED) < _MISSING_PROBABILITY
        if self.is_edit:
            position = self.edited_position()
            if position.channel == f"channel_{channel}":
                values[position.index] += 257 / 256
                mask[position.index] = False
        return pa.array(values, mask=mask, type=pa.float64())

    def create_record(self) -> Record:
        """Build lazy signals that retain seeds, rather than all decoded arrays."""
        channels, length = self.shape()
        signals = [
            Signal.from_loader(
                spec=_SPEC,
                name=f"channel_{channel}",
                time_axis=OrdinalAxis(),
                n_values=length,
                loader=partial(self.channel_values, channel),
            )
            for channel in range(channels)
        ]
        return Record(sources=[Source("synthetic", signals=signals)], metadata={"generation_group": self.group_id})

    def reference(self) -> AlignmentReference:
        """Compute exact targets and retain references separately from the model input."""
        if self.family is AlignmentFamily.FACTS:
            answers = self.fact_answers()
        else:
            channels, _ = self.shape()
            values = {f"channel_{channel}": self.channel_values(channel) for channel in range(channels)}
            answers = []
            for position in self.requested_positions():
                value = values[position.channel][position.index].as_py()
                text = "missing" if value is None else str(value)
                answers.append(ReferencedValue(label=position.label(), value=text, sources=(position,)))
        variant = "original"
        if self.is_edit:
            variant = "requested_edit" if self.edited_position() in self.requested_positions() else "irrelevant_edit"
        return AlignmentReference(
            family=self.family,
            group_id=self.group_id,
            difficulty=self.difficulty,
            variant=variant,
            answers=tuple(answers),
        )

    def fact_answers(self) -> list[ReferencedValue]:
        """Describe extrema, all tied indices, and exact arithmetic with supporting positions."""
        values = self.channel_values(0).to_pylist()
        observed = [(index, value) for index, value in enumerate(values) if value is not None]
        answers = []
        for operation, extreme in (
            ("min", min(value for _, value in observed)),
            ("max", max(value for _, value in observed)),
        ):
            indices = [index for index, value in observed if value == extreme]
            sources = tuple(SourcePosition(channel="channel_0", index=index) for index in indices)
            answers.append(ReferencedValue(label=f"{operation}(channel_0)", value=str(extreme), sources=sources))
            for ordinal, index in enumerate(indices):
                answers.append(
                    ReferencedValue(label=f"{operation}_at(channel_0)#{ordinal}", value=str(index), sources=sources)
                )
        left, right = (SourcePosition(channel="channel_0", index=index) for index in (0, 1))
        difference = Decimal(str(values[0])) - Decimal(str(values[1]))
        for label, value in (
            (f"difference({left.label()},{right.label()})", str(difference)),
            (f"greater({left.label()},{right.label()})", str(int(values[0] > values[1]))),
        ):
            answers.append(ReferencedValue(label=label, value=value, sources=(left, right)))
        return answers


@dataclass(frozen=True)
class LongSeriesRecording(SyntheticRecording):
    """Version-two recipe: locate values in 10-1,000-position source series.

    The original recipe stays available to reproduce version one. This recipe
    changes input lengths and scalar address selection while reusing source-value,
    missingness, counterfactual and reference construction.
    """

    generation: ClassVar[int] = 2
    length_bands: ClassVar[tuple[tuple[int, int], ...]] = ((10, 31), (32, 127), (128, 511), (512, 1000))

    @property
    def group_id(self) -> str:
        """Identify version-two groups independently of the original corpus."""
        return f"v{self.generation}/{super().group_id}"

    def rng(self, purpose: int) -> np.random.Generator:
        """Separate version-two sources from all version-one random streams."""
        seed = np.random.SeedSequence(
            [
                20261129,
                self.generation,
                _SPLIT_SEEDS[self.split],
                SYNTHETIC_FAMILIES.index(self.family),
                self.group_index,
                purpose,
            ]
        )
        return np.random.default_rng(seed)

    def shape(self) -> tuple[int, int]:
        """Draw long-biased lengths, retaining the same shape across edited pairs."""
        rng = self.rng(0)
        band = int(rng.choice(4, p=[0.05, 0.15, 0.40, 0.40]))
        minimum, maximum = self.length_bands[band]
        length = int(rng.integers(minimum, maximum + 1))
        channels = int(rng.integers(2, 7)) if self.family is AlignmentFamily.CHANNELS else 1
        if self.difficulty == "many_channels":
            channels = int(rng.integers(7, 13))
        return channels, length

    @property
    def difficulty(self) -> Literal["standard", "long", "many_channels", "numeric_range"]:
        """Hold out numeric ranges and channel counts, not lengths seen in training."""
        if self.split is not Split.TEST or self.group_index % 10 < _STANDARD_SLOTS:
            return "standard"
        return "many_channels" if self.family is AlignmentFamily.CHANNELS else "numeric_range"

    def requested_positions(self) -> tuple[SourcePosition, ...]:
        """Query one address for scalar retrieval, preserving all other source values."""
        if self.family is not AlignmentFamily.SCALAR:
            return super().requested_positions()
        _, length = self.shape()
        index = int(self.rng(1).integers(length))
        return (SourcePosition(channel="channel_0", index=index),)


@dataclass(frozen=True)
class BoundedSeriesRecording(LongSeriesRecording):
    """Version-three sources generated at 10-500 positions, without truncating data."""

    generation: ClassVar[int] = 3
    length_bands: ClassVar[tuple[tuple[int, int], ...]] = ((10, 31), (32, 127), (128, 255), (256, 500))
