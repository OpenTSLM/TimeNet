"""HEARTS tasks built from windows of continuous HARESPOD recordings."""

from pathlib import Path

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import iter_cases, local_timestamp_us
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import (
    derived_signal,
    parent_records,
    sample_offsets,
    timestamp_positions,
)
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import TimedRecord
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import REPO, REVISION
from timenet_connectors.datasets.yang_ai_lab.hearts_harespod.records import case_records
from timenet_connectors.datasets.yang_ai_lab.hearts_harespod.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts_harespod.tasks import convert_case
from timenet_connectors.sources.huggingface_hub import hub_snapshot


class HeartsHarespodConnector(BaseConnector[list[Path]]):
    """Source windows are selected for altitude ranking and signal pairing."""

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """The HARESPOD cases are downloaded from the fixed HEARTS revision.

        Returns:
            Paths to the downloaded release roots.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("harespod/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """Ranking windows are matched by time. Pairing windows with reset clocks are matched by sample values.

        Returns:
            The HEARTS HARESPOD task dataset with the selected windows.
        """
        parents = parent_records(context)
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(raw_refs[0], TASKS):
            original = parents[f"harespod-{case.subject()}"]
            records = case_records(case)
            for built in (*records.inputs.values(), *records.candidates.values()):
                _derive_record(built, original, reset_clock=bool(records.candidates))
                dataset.add_record(record=built.record)
            dataset.add_tasks(tasks=[convert_case(case, records)])
        return dataset


def _derive_record(built: TimedRecord, original: Record, *, reset_clock: bool) -> None:
    """Benchmark signal values are replaced with matching samples from the original recording."""
    original_signals = {signal.name: signal for signal in original.signals}
    parent_origin = local_timestamp_us(original.metadata["recording_start_local"])
    for source in built.record.sources:
        source.signals = tuple(
            _window(signal, original_signals[signal.name], built.origin_us, parent_origin, reset_clock=reset_clock)
            for signal in source.signals
        )
    built.record.metadata.update(
        {"parent_dataset": "oca-john/harespod@1.0.0", "parent_record": original.metadata["source_record_id"]}
    )


def _window(expected: Signal, original: Signal, child_origin: int, parent_origin: int, *, reset_clock: bool) -> Signal:
    positions = (
        None
        if reset_clock
        else timestamp_positions(original, sample_offsets(expected) + child_origin, origin_us=parent_origin)
    )

    def load() -> pa.Array:
        values = original.to_arrow()
        if positions is not None:
            return values.take(pa.array(positions))
        return _match_window(expected, original, values)

    signal = derived_signal(expected, original, load, parent="oca-john/harespod@1.0.0")
    signal.metadata["selection"] = "unique matching window; clock reset to zero" if reset_clock else "source timestamps"
    return signal


def _match_window(expected: Signal, original: Signal, values: pa.Array) -> pa.Array:
    """A single source window is matched by its values and checked for the same sample timing.

    Returns:
        The samples from the matching window.

    Raises:
        TimeFFormatError: If there is no unique match or the sample timing differs.
    """
    reference = expected.to_numpy()
    actual = values.to_numpy()
    if len(reference) > len(actual):
        raise TimeFFormatError(f"{expected.name}: benchmark window is longer than the original recording")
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
        raise TimeFFormatError(f"{expected.name}: expected one original HARESPOD window, found {len(matches)}")
    start = matches[0]
    offsets = sample_offsets(original)[start : start + len(reference)]
    expected_offsets = sample_offsets(expected)
    if not np.array_equal(offsets - offsets[0], expected_offsets - expected_offsets[0]):
        raise TimeFFormatError(f"{expected.name}: matched HARESPOD window has a different sample clock")
    return values.slice(start, len(reference))


CONNECTOR = HeartsHarespodConnector
