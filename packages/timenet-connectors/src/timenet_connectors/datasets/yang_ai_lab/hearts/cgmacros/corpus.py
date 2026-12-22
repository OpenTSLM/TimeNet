"""HEARTS glucose tasks built from CGMacros recordings."""

from collections.abc import Mapping
from typing import cast

import pyarrow as pa
from typing_extensions import override

from timenet.dataset import Record, Signal, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ForecastingTask, TSEditingTask
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.records import (
    GlucoseMask,
    case_records,
    original_record_ids_of_case,
    photographs_source,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.release import (
    GLUCOSE_COLUMN,
    ORIGINAL_COLUMNS,
    TASKS,
    GlucoseTaskDef,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.cgmacros.tasks import create_task
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    ParentRecords,
    benchmark_signal_checked_against_original,
    sample_offsets,
    timestamp_positions,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import TimedRecord


class CgmacrosCorpus(HeartsCorpus[GlucoseTaskDef]):
    """Glucose windows and meal data are assembled for the HEARTS cases.

    Prompts, answers, and meal photographs come from the HEARTS release. Input windows are
    selected from the CGMacros recordings by timestamp. For imputation tasks, the published
    masks are applied to the selected glucose readings.
    """

    parent_alias = ParentAlias("cgmacros")

    def __init__(self, tasks: Mapping[str, GlucoseTaskDef] = TASKS) -> None:
        super().__init__(tasks)

    @override
    def parent_record_ids_of_case(self, case: Case[GlucoseTaskDef]) -> tuple[str, ...]:
        """The recordings of the subjects in the case are requested."""
        return original_record_ids_of_case(case)

    @override
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[GlucoseTaskDef], parent: ParentRecords) -> None:
        """Source windows are selected and glucose readings are masked for imputation tasks."""
        records = case_records(case)
        mask = GlucoseMask.from_case(case, records[0].origin_us) if case.definition.task_type is TSEditingTask else None
        for built in records:
            built.record.metadata["parent_dataset"] = str(parent.release)
            _derive_inputs(case, built, parent, mask)
        if case.definition.photographs:
            window = records[0].record
            window.sources = (*window.sources, photographs_source(case))
        for built in records:
            dataset.add_record(record=built.record)
        task = create_task(case, records, mask)
        if isinstance(task, (ForecastingTask, TSEditingTask)):
            dataset.add_record(_derive_target(case, records[0], task, parent))
        dataset.add_tasks(tasks=[task])


def _derive_target(
    case: Case[GlucoseTaskDef], built: TimedRecord, task: ForecastingTask | TSEditingTask, parent: ParentRecords
) -> Record:
    """Expected readings are derived from the source recording before masking."""
    target = cast("tuple[Record, ...]", task.targets)[0]
    target.sources[0].signals = tuple(_signal(case, built, signal, parent) for signal in target.signals)
    return target


def _derive_inputs(
    case: Case[GlucoseTaskDef], built: TimedRecord, parent: ParentRecords, mask: GlucoseMask | None
) -> None:
    for source in built.record.sources:
        source.signals = tuple(_signal(case, built, signal, parent, mask=mask) for signal in source.signals)


def _signal(
    case: Case[GlucoseTaskDef],
    built: TimedRecord,
    expected: Signal,
    parent: ParentRecords,
    *,
    mask: GlucoseMask | None = None,
) -> Signal:
    original_record = parent.record_with_source_id(str(built.record.metadata["parent_record"]))
    column = ORIGINAL_COLUMNS.get(expected.name, expected.name)
    matches = [signal for signal in original_record.signals if signal.name == column]
    if len(matches) != 1:
        raise TimeNetConnectorError(f"{case.id}: expected one {column!r} signal, found {len(matches)}")
    original = matches[0]
    origin = local_timestamp_us(original_record.metadata["recording_start_local"])
    timestamps = sample_offsets(expected) + built.origin_us
    if case.definition.clock_starts_at_meal:
        timestamps += local_timestamp_us(case.payload["meal_time"])
    positions = timestamp_positions(original, timestamps, origin_us=origin)

    def load() -> pa.Array:
        values = original.to_arrow().take(pa.array(positions))
        if mask is None or column != GLUCOSE_COLUMN:
            return values
        masked = values.to_numpy(zero_copy_only=False).copy()
        masked[mask.rows] = 0
        return pa.array(masked, type=pa.float64())

    return benchmark_signal_checked_against_original(expected, original, load, parent=parent.release)
