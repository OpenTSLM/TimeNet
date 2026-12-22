"""TimeF conversion for VerbalTS windows and their captions.

Each window is stored as a record. Each caption is used as the prompt for a generation task in the window's split.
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
    """Names for annotations that identify the source of a window."""

    COMPONENT = "component"
    """The name of the source component in the release."""


class VerbalTsConnector(BaseConnector[list[VerbalTsComponent]]):
    """Connector for the six VerbalTS components stored on Google Drive."""

    async def download_async(self, cache_dir: Path) -> list[VerbalTsComponent]:  # ruff: ignore[no-self-use] - BaseConnector override
        """The pinned files are downloaded and checked against their recorded checksums."""
        components = components_in(cache_dir)
        await download_files([artifact for component in components for artifact in component.pinned_artifacts()])
        return components

    def convert(self, raw_refs: list[VerbalTsComponent]) -> TimeFDataset:
        """Window records are built with lazy values. Generation tasks are streamed from the caption arrays.

        Returns:
            The dataset with one record per window.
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
    """Window annotations shared by all windows with the same attribute value."""

    def __init__(self, component: VerbalTsComponent) -> None:
        self.component = Annotation(key=VerbalTsKey.COMPONENT, value=component.name)
        self._by_column_and_code = {
            column: attribute.annotations_by_code() for column, attribute in component.config.attributes.items()
        }

    def annotations_of_window_codes(self, codes: Sequence[int], window_id: str) -> dict[str, Annotation]:
        """Attribute codes are matched to annotations in ``meta.json`` column order.

        Returns:
            The selected annotations keyed by their source column names.

        Raises:
            TimeFFormatError: If a code has no value in ``release.yaml``.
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
    """The records and their captions for a single source split."""

    split: VerbalTsSplit
    records: tuple[Record, ...]
    """One record per window, in source row order."""
    captions: np.ndarray
    """The caption array with shape ``(windows, captions per window)``."""

    @classmethod
    def read_from_component(
        cls, component: VerbalTsComponent, split: VerbalTsSplit, annotations: ComponentAnnotations
    ) -> Self:
        """Window records are built from the memory-mapped arrays of a split.

        Returns:
            Records and captions in source row order.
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
        """Generation tasks are yielded in window order, then caption order."""
        timenet_split = self.split.timenet_split
        for record, window_captions in zip(self.records, self.captions, strict=True):
            for caption in window_captions:
                yield TSGenerationTask(prompt=str(caption), targets=(record,), split=timenet_split)


def _window_signals(
    arrays: SplitArrays, row: int, channel_names: tuple[str, ...], spec: TimeSeriesSpec, axis: TimeAxis
) -> tuple[Signal, ...]:
    """A lazy signal is created for each channel in array order."""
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
