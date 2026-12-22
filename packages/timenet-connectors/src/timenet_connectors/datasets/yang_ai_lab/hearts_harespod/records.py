"""Input windows and pairing candidates from HARESPOD cases."""

from typing import NamedTuple

from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import FrameLayout, TimedRecord, frame_record
from timenet_connectors.datasets.yang_ai_lab.hearts_harespod.release import CANDIDATE_KEYS, COLUMN_SPECS, WINDOW_NAMES


_LAYOUT = FrameLayout(COLUMN_SPECS, ("timestamp",), ("timestamp_min",))


class CaseRecords(NamedTuple):
    """The input and candidate windows for one HARESPOD case, keyed by label."""

    inputs: dict[str, TimedRecord]
    candidates: dict[str, TimedRecord]


def case_records(case: Case) -> CaseRecords:
    """Candidate and input windows are built in the order used in the question."""
    input_key = str(case.definition.inputs[0])
    candidate_key = CANDIDATE_KEYS.get(case.task)
    return CaseRecords(_records(case, input_key), {} if candidate_key is None else _records(case, candidate_key))


def _records(case: Case, key: str) -> dict[str, TimedRecord]:
    """Windows are built from the named frames in the case.

    Returns:
        Records keyed by their labels in the question.

    Raises:
        TimeFFormatError: If the frame names differ from those in the question.
    """
    names = WINDOW_NAMES[key]
    windows = case.payload[key]
    if set(windows) != set(names.values()):
        raise TimeFFormatError(f"{case.id}: expected {list(names.values())} in {key}, found {list(windows)}")
    return {
        label: frame_record(case, name, {(key, name): windows[name]}, _LAYOUT, subject=case.subject())
        for label, name in names.items()
    }
