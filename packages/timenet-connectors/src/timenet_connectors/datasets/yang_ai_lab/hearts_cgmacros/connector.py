"""Derive HEARTS CGMacros inputs from the pinned original CGMacros parent."""

from pathlib import Path
from typing import cast

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet.types import ForecastingTask, TSEditingTask
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.records import case_records
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.tasks import convert_case
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, iter_cases, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import (
    derived_signal,
    parent_records,
    sample_offsets,
    timestamp_positions,
)
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import TimedRecord
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import REPO, REVISION
from timenet_connectors.sources.huggingface_hub import hub_snapshot


class HeartsCgmacrosConnector(BaseConnector[list[Path]]):
    """The CGMacros sub-benchmark, independently buildable and usable."""

    values_backend = ValuesBackend.ZARR

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """Fetch the pinned case selection and benchmark annotations.

        Returns:
            The frozen release root.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("cgmacros/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """Select and transform parent recordings, then attach HEARTS tasks.

        Returns:
            A child dataset with independent transformed values.

        """
        parents = parent_records(context)
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(raw_refs[0], TASKS):
            records = case_records(case)
            for built in records:
                _derive_inputs(case, built, parents)
                dataset.add_record(record=built.record)
            task = convert_case(case, records)
            if isinstance(task, (ForecastingTask, TSEditingTask)):
                dataset.add_record(_derive_target(case, records[0], task, parents))
            dataset.add_tasks(tasks=[task])
        return dataset


def _derive_target(
    case: Case, built: TimedRecord, task: ForecastingTask | TSEditingTask, parents: dict[str, Record]
) -> Record:
    """Return the target with values derived from the unmasked parent recording."""
    target = cast("tuple[Record, ...]", task.targets)[0]
    parent = parents[str(built.record.metadata["parent_record"])]
    target.sources[0].signals = tuple(_signal(case, built, signal, parent, mask=False) for signal in target.signals)
    return target


def _derive_inputs(case: Case, built: TimedRecord, parents: dict[str, Record]) -> None:
    key = str(built.record.metadata["parent_record"])
    if key not in parents:
        raise TimeFFormatError(f"{case.id}: missing CGMacros parent {key!r}")
    parent = parents[key]
    built.record.metadata["parent_dataset"] = "physionet/cgmacros@1.0.0"
    for source in built.record.sources:
        if source.name == "image_mapping":
            # These are separately published benchmark assets, not copies of a parent signal.
            source.metadata["source"] = f"{REPO}@{REVISION}/{case.directory}/{case.index}.pkl"
            continue
        source.signals = tuple(_signal(case, built, signal, parent, mask=True) for signal in source.signals)


def _signal(case: Case, built: TimedRecord, expected: Signal, parent: Record, *, mask: bool) -> Signal:
    column = "Libre GL" if expected.name == "CGM (mg/dL)" else expected.name
    matches = [signal for signal in parent.signals if signal.name == column]
    if len(matches) != 1:
        raise TimeFFormatError(f"{case.id}: expected one {column!r} signal, found {len(matches)}")
    original = matches[0]
    origin = local_timestamp_us(parent.metadata["recording_start_local"])
    timestamps = sample_offsets(expected) + built.origin_us
    if case.task == "iauc_calculation":
        timestamps += local_timestamp_us(case.payload["meal_time"])
    positions = timestamp_positions(original, timestamps, origin_us=origin)
    masked = np.zeros(len(positions), dtype=bool)
    if mask and "mask_start" in case.payload and column == "Libre GL":
        masked = (timestamps >= local_timestamp_us(case.payload["mask_start"])) & (
            timestamps <= local_timestamp_us(case.payload["mask_end"])
        )

    def load() -> pa.Array:
        values = original.to_arrow().take(pa.array(positions)).to_numpy(zero_copy_only=False).copy()
        values[masked] = 0
        return pa.array(values, type=pa.float64())

    return derived_signal(expected, original, load, parent="physionet/cgmacros@1.0.0")


CONNECTOR = HeartsCgmacrosConnector
