"""Aionic's corrected edition of VerbalTS for text-conditioned signal generation."""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import partial
from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis, RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, Split, TimeSeriesSpec, TSGenerationTask, ureg
from timenet_connectors.datasets.aionic_fixed.verbalts.release import COMPONENTS, Component, artifacts
from timenet_connectors.datasets.aionic_fixed.verbalts.source import Partition, partitions
from timenet_connectors.download import download_files


def _load_channel(part: Partition, row: int, column: int) -> pa.Array:
    values = part.arrays.values[row, :, column]
    if part.scale is not None:
        values = (values - part.scale.mean[column]) / part.scale.std[column]
    return pa.array(np.ascontiguousarray(values))


def _instruction(component: Component, channels: tuple[str, ...]) -> str:
    rate = component.rate_hz
    cadence = (
        "at successive steps" if rate is None else (f"at {rate} Hz" if rate >= 1 else f"every {1 / rate / 60} minutes")
    )
    # The renderer emits channels in name order.
    names = ", ".join(sorted(channels))
    instruction = (
        f"Generate {component.steps} samples per channel {cadence} for {component.name}. "
        f"Return these channels in order: {names}. Values are dimensionless z-scores."
    )
    if component.name == "synthetic_m":
        instruction += (
            " In the description, an x-axis flip reverses time and a y-axis flip negates values."
            " Shifts wrap around. Forward moves values to earlier steps and backward to later steps."
        )
    return instruction


@dataclass(frozen=True)
class _Example:
    record: Record
    split: Split
    instruction: str
    caption: str

    def task(self) -> TSGenerationTask:
        return TSGenerationTask(
            prompt=f"{self.instruction}\n\n{self.caption}", targets=(self.record,), split=self.split
        )


def _examples(root: Path, component: Component) -> Iterator[_Example]:
    spec = TimeSeriesSpec(
        spec_type=component.kind,
        name=f"{component.measurement} (z-scored)",
        unit_value=ureg.dimensionless,
        dtype="float64",
    )
    axis = RegularAxis.from_rate_hz(component.rate_hz) if component.rate_hz else OrdinalAxis()
    origin = Annotation("component", value=component.name)
    attributes = tuple(attribute.annotations() for attribute in component.attributes)
    instructions: dict[tuple[str, ...], str] = {}
    for part in partitions(root, component):
        for row in part.rows.tolist():
            window_id = f"verbalts-{component.name}-{part.prefix}-{row:05d}"
            codes = part.arrays.codes[row].tolist()
            caption = part.arrays.captions[row, 0].item()
            channels = component.channels
            if component.single_variable:
                variable = str(component.attributes[0].labels[codes[0]])
                if not caption.partition("\n")[0].endswith(f" {variable}."):
                    raise TimeNetConnectorError(f"{window_id}: caption does not name {variable}")
                channels = (variable,)
            if channels not in instructions:
                instructions[channels] = _instruction(component, channels)
            signals = tuple(
                Signal.from_loader(
                    spec=spec,
                    name=name,
                    time_axis=axis,
                    loader=partial(_load_channel, part, row, column),
                    n_values=component.steps,
                )
                for column, name in enumerate(channels)
            )
            annotations = [origin, *(labels[code] for labels, code in zip(attributes, codes, strict=True))]
            record = Record(
                metadata={"source_record_id": window_id},
                annotations=annotations,
                sources=(Source(name=f"VerbalTS {component.name}", signals=signals),),
            )
            yield _Example(record, part.split, instructions[channels], caption)


class VerbalTsConnector(BaseConnector[Path]):
    """One generation task is built for each retained VerbalTS window."""

    async def download_async(self, cache_dir: Path) -> Path:  # ruff: ignore[no-self-use] - BaseConnector override
        """The 60 pinned files are downloaded into their component directories."""
        await download_files(artifacts(cache_dir))
        return cache_dir

    def convert(self, raw_refs: Path) -> TimeFDataset:
        """Each task is paired with its own window, starting at sample zero."""
        dataset = TimeFDataset(metadata=self.metadata())
        examples = []
        for component in COMPONENTS:
            for example in _examples(raw_refs, component):
                dataset.add_record(example.record)
                examples.append(example)
        dataset.set_task_stream([TSGenerationTask], lambda: (example.task() for example in examples))
        return dataset


CONNECTOR = VerbalTsConnector
