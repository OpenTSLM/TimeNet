"""Convert VerbalTS windows and captions to TimeF records and generation tasks.

Each window becomes a record. Each caption becomes a task in the window's split. Values stay in
memory-mapped arrays until they are read, and tasks are streamed from the caption arrays.
"""

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from enum import StrEnum
from itertools import chain
from pathlib import Path
from typing import Self

import numpy as np

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import TimeAxis
from timenet.errors import TimeFFormatError
from timenet.types import Annotation, TimeSeriesSpec, TSGenerationTask
from timenet_connectors.datasets.seqml.verbalts.release import SplitArray, VerbalTsSplit
from timenet_connectors.datasets.seqml.verbalts.source import SplitArrays, VerbalTsComponent, components_in
from timenet_connectors.download import download_files


class VerbalTsKey(StrEnum):
    """Keys for window provenance annotations."""

    COMPONENT = "component"
    """The component name used by the release."""


class VerbalTsConnector(BaseConnector[list[VerbalTsComponent]]):
    """Convert the six VerbalTS components from Google Drive."""

    async def download_async(self, cache_dir: Path) -> list[VerbalTsComponent]:  # ruff: ignore[no-self-use] - BaseConnector override
        """Download the pinned files of every component, and return the components."""
        components = components_in(cache_dir)
        await download_files([artifact for component in components for artifact in component.pinned_artifacts()])
        return components

    def convert(self, raw_refs: list[VerbalTsComponent]) -> TimeFDataset:
        """Build a record for each window, and stream one generation task for each caption.

        Returns:
            The converted dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        all_split_windows: list[SplitWindows] = []
        for component in raw_refs:
            component.check_meta_matches_release()
            for attribute in component.config.attributes.values():
                dataset.annotate(attribute.vocabulary_annotation(component.name))
            annotations = ComponentAnnotations(component)
            for split in VerbalTsSplit:
                split_windows = SplitWindows.read_from_component(component, split, annotations)
                for record in split_windows.records:
                    dataset.add_record(record)
                all_split_windows.append(split_windows)
        dataset.set_task_stream(
            [TSGenerationTask],
            lambda: chain.from_iterable(windows.iter_generation_tasks() for windows in all_split_windows),
        )
        return dataset


class ComponentAnnotations:
    """The annotation objects that the windows of one component share.

    One annotation object is made for each attribute value. All windows with that value share it,
    so the writer stores each value once.
    """

    def __init__(self, component: VerbalTsComponent) -> None:
        self.component = Annotation(key=VerbalTsKey.COMPONENT, value=component.name)
        self._by_column_and_code = {
            column: attribute.annotations_by_code() for column, attribute in component.config.attributes.items()
        }

    def annotations_of_window_codes(self, codes: Sequence[int], window_id: str) -> dict[str, Annotation]:
        """Return a window's attribute annotations by ``meta.json`` column, in column order.

        Raises:
            TimeFFormatError: If ``release.yaml`` gives no value for a code.
        """
        annotations: dict[str, Annotation] = {}
        for (column, annotations_by_code), code in zip(self._by_column_and_code.items(), codes, strict=True):
            if code not in annotations_by_code:
                raise TimeFFormatError(
                    f"{window_id} holds code {code} for {column!r}, but release.yaml gives no value for it"
                )
            annotations[column] = annotations_by_code[code]
        return annotations


@dataclass(frozen=True)
class SplitWindows:
    """The window records of one split, and the captions that describe them."""

    split: VerbalTsSplit
    records: tuple[Record, ...]
    """One record for each window, in source row order."""
    captions: np.ndarray
    """Captions shaped (windows, captions per window), in source row order."""

    @classmethod
    def read_from_component(
        cls, component: VerbalTsComponent, split: VerbalTsSplit, annotations: ComponentAnnotations
    ) -> Self:
        """Read the windows of one split, and build a record with lazy signals for each.

        Returns:
            The records and the captions of the split.
        """
        arrays = component.open_split(split)
        config = component.config
        spec = config.spec.to_time_series_spec()
        source_name = f"VerbalTS {component.name}"
        placements = config.place_windows(
            arrays.values, arrays.codes, component.file_label(SplitArray.VALUES.file_name(split))
        )
        axis_by_start_step = {
            start_step: config.axis.time_axis_at_step(start_step)
            for start_step in sorted({placement.start_step for placement in placements})
        }
        records: list[Record] = []
        for row, placement in enumerate(placements):
            window_id = component.source_record_id(split, row)
            window_annotations = annotations.annotations_of_window_codes(arrays.codes[row].tolist(), window_id)
            channel_names = config.channel_names_of_window(window_annotations, str(arrays.captions[row, 0]), window_id)
            signals = _window_signals(arrays, row, channel_names, spec, axis_by_start_step[placement.start_step])
            record = Record(
                metadata={"source_record_id": window_id},
                sources=(Source(name=source_name, signals=signals),),
                start_time=placement.origin,
            )
            record.add_annotations((annotations.component, *window_annotations.values()))
            records.append(record)
        return cls(split=split, records=tuple(records), captions=arrays.captions)

    def iter_generation_tasks(self) -> Iterator[TSGenerationTask]:
        """Yield one text-to-series task for each caption, in row and caption order."""
        timenet_split = self.split.timenet_split
        for record, window_captions in zip(self.records, self.captions, strict=True):
            for caption in window_captions:
                yield TSGenerationTask(prompt=str(caption), targets=(record,), split=timenet_split)


def _window_signals(
    arrays: SplitArrays, row: int, channel_names: tuple[str, ...], spec: TimeSeriesSpec, axis: TimeAxis
) -> tuple[Signal, ...]:
    """Return one lazy signal for each channel of a window, in array order."""
    return tuple(
        Signal.from_loader(
            spec=spec,
            name=name,
            time_axis=axis,
            loader=arrays.channel_values_loader(row, channel),
            n_values=arrays.n_steps,
        )
        for channel, name in enumerate(channel_names)
    )


CONNECTOR = VerbalTsConnector
