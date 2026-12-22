"""HEARTS tasks built from windows of continuous HARESPOD recordings."""

from collections.abc import Mapping

import numpy as np
import pyarrow as pa
from typing_extensions import override

from timenet.dataset import Record, Signal, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    ParentRecords,
    benchmark_signal_checked_against_original,
    sample_offsets,
    timestamp_positions,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.records import case_records
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.release import TASKS, WindowTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.tasks import convert_case
from timenet_connectors.datasets.yang_ai_lab.hearts.records import TimedRecord


SELECTED_BY_TIMESTAMP = "source timestamps"
SELECTED_BY_VALUES = "unique matching window; clock reset to zero"


class HarespodCorpus(HeartsCorpus[WindowTaskDef]):
    """Source windows are selected for altitude ranking and signal pairing.

    Ranking windows are matched by exact timestamps. Pairing windows use a reset clock and are
    matched by sample values and timing.
    """

    parent_alias = ParentAlias("harespod")

    def __init__(self, tasks: Mapping[str, WindowTaskDef] = TASKS) -> None:
        super().__init__(tasks)

    @override
    def parent_record_ids_of_case(self, case: Case[WindowTaskDef]) -> tuple[str]:
        """The continuous recording of the subject is requested."""
        return (_recording_record_id(case),)

    @override
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[WindowTaskDef], parent: ParentRecords) -> None:
        """Ranking windows are matched by time. Pairing windows with reset clocks are matched by sample values."""
        original = parent.record_with_source_id(_recording_record_id(case))
        records = case_records(case)
        for built in (*records.inputs.values(), *records.candidates.values()):
            _derive_record(built, original, parent, reset_clock=bool(records.candidates))
            dataset.add_record(record=built.record)
        dataset.add_tasks(tasks=[convert_case(case, records)])


def _recording_record_id(case: Case[WindowTaskDef]) -> str:
    return f"harespod-{case.subject()}"


def _derive_record(built: TimedRecord, original: Record, parent: ParentRecords, *, reset_clock: bool) -> None:
    """Benchmark signal values are replaced with matching samples from the original recording."""
    original_signals = {signal.name: signal for signal in original.signals}
    parent_origin = local_timestamp_us(original.metadata["recording_start_local"])
    for source in built.record.sources:
        windows = []
        for expected in source.signals:
            original_signal = original_signals[expected.name]
            if reset_clock:
                positions = positions_of_matching_window(expected, original_signal)
            else:
                timestamps = sample_offsets(expected) + built.origin_us
                positions = timestamp_positions(original_signal, timestamps, origin_us=parent_origin)
            selection = SELECTED_BY_VALUES if reset_clock else SELECTED_BY_TIMESTAMP
            windows.append(selected_window(expected, original_signal, positions, parent, selection=selection))
        source.signals = tuple(windows)
    built.record.metadata.update(parent.lineage_of_copy(original))


def selected_window(
    expected: Signal, original: Signal, positions: np.ndarray, parent: ParentRecords, *, selection: str
) -> Signal:
    """The selected samples of the original signal are checked against a benchmark window.

    Returns:
        The benchmark window. Its metadata gives the way the samples were selected and the time
        of the first sample in the original recording.
    """

    def load() -> pa.Array:
        return original.to_arrow().take(pa.array(positions))

    signal = benchmark_signal_checked_against_original(expected, original, load, parent=parent.release)
    signal.metadata.update(selection=selection, parent_start_us=int(sample_offsets(original)[positions[0]]))
    return signal


def positions_of_matching_window(expected: Signal, original: Signal) -> np.ndarray:
    """A single source window is matched by its values and checked for the same sample timing.

    Returns:
        The positions of the matching samples in the original signal.

    Raises:
        TimeNetConnectorError: If there is no unique match or the sample timing differs.
    """
    reference = expected.to_numpy()
    actual = original.to_numpy()
    if len(reference) > len(actual):
        raise TimeNetConnectorError(f"{expected.name}: benchmark window is longer than the original recording")
    starts = np.flatnonzero(np.isclose(actual[: len(actual) - len(reference) + 1], reference[0], rtol=1e-7, atol=1e-8))
    # Narrow candidates before comparing full windows, especially for piecewise-constant HR.
    for offset in (len(reference) // 2, len(reference) - 1):
        starts = starts[np.isclose(actual[starts + offset], reference[offset], rtol=1e-7, atol=1e-8)]
    matches = [
        int(start)
        for start in starts
        if np.allclose(actual[start : start + len(reference)], reference, rtol=1e-7, atol=1e-8)
    ]
    if len(matches) != 1:
        raise TimeNetConnectorError(f"{expected.name}: expected one original HARESPOD window, found {len(matches)}")
    start = matches[0]
    offsets = sample_offsets(original)[start : start + len(reference)]
    expected_offsets = sample_offsets(expected)
    if not np.array_equal(offsets - offsets[0], expected_offsets - expected_offsets[0]):
        raise TimeNetConnectorError(f"{expected.name}: matched HARESPOD window has a different sample clock")
    return np.arange(start, start + len(reference))
