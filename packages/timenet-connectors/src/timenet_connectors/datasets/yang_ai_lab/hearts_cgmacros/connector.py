"""HEARTS glucose tasks built from CGMacros recordings."""

from pathlib import Path
from typing import cast

import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet.types import ForecastingTask, TSEditingTask
from timenet.types.reference_keys import ParentAlias
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.records import GlucoseMask, case_records
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts_cgmacros.tasks import create_task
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
    """Glucose windows and meal data are assembled for the HEARTS cases."""

    values_backend = ValuesBackend.ZARR

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """The CGMacros cases are downloaded from the fixed HEARTS revision.

        Returns:
            Paths to the downloaded release roots.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("cgmacros/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """Source windows are selected and glucose readings are masked for imputation tasks.

        Returns:
            The HEARTS CGMacros task dataset with its derived signals.
        """
        parents = parent_records(context)
        release = str(context.references[ParentAlias("original")])
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(raw_refs[0], TASKS):
            records = case_records(case)
            mask = (
                GlucoseMask.from_case(case, records[0].origin_us)
                if case.definition.task_type is TSEditingTask
                else None
            )
            for built in records:
                built.record.metadata["parent_dataset"] = release
                _derive_inputs(case, built, parents, mask)
                dataset.add_record(record=built.record)
            task = create_task(case, records, mask)
            if isinstance(task, (ForecastingTask, TSEditingTask)):
                dataset.add_record(_derive_target(case, records[0], task, parents))
            dataset.add_tasks(tasks=[task])
        return dataset


def _derive_target(
    case: Case, built: TimedRecord, task: ForecastingTask | TSEditingTask, parents: dict[str, Record]
) -> Record:
    """Expected readings are derived from the source recording before masking."""
    target = cast("tuple[Record, ...]", task.targets)[0]
    parent = parents[str(built.record.metadata["parent_record"])]
    target.sources[0].signals = tuple(_signal(case, built, signal, parent) for signal in target.signals)
    return target


def _derive_inputs(case: Case, built: TimedRecord, parents: dict[str, Record], mask: GlucoseMask | None) -> None:
    key = str(built.record.metadata["parent_record"])
    if key not in parents:
        raise TimeFFormatError(f"{case.id}: missing CGMacros parent {key!r}")
    parent = parents[key]
    for source in built.record.sources:
        if source.name == "image_mapping":
            # These are separately published benchmark assets, not copies of a parent signal.
            source.metadata["source"] = f"{REPO}@{REVISION}/{case.directory}/{case.path.name}"
            continue
        source.signals = tuple(_signal(case, built, signal, parent, mask=mask) for signal in source.signals)


def _signal(
    case: Case, built: TimedRecord, expected: Signal, parent: Record, *, mask: GlucoseMask | None = None
) -> Signal:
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

    def load() -> pa.Array:
        values = original.to_arrow().take(pa.array(positions))
        if mask is None or column != "Libre GL":
            return values
        masked = values.to_numpy(zero_copy_only=False).copy()
        masked[mask.rows] = 0
        return pa.array(masked, type=pa.float64())

    return derived_signal(expected, original, load, parent=str(built.record.metadata["parent_dataset"]))


CONNECTOR = HeartsCgmacrosConnector
