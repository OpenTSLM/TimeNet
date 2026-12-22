"""Input windows and pairing candidates from HARESPOD cases."""

from typing import NamedTuple

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.release import COLUMN_SPECS, WINDOW_NAMES, WindowTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.records import FrameLayout, TimedRecord, frame_record


_LAYOUT = FrameLayout(COLUMN_SPECS, ("timestamp",), ("timestamp_min",))


class CaseRecords(NamedTuple):
    """The input and candidate windows for one HARESPOD case, keyed by label."""

    inputs: dict[str, TimedRecord]
    candidates: dict[str, TimedRecord]


def case_records(case: Case[WindowTaskDef]) -> CaseRecords:
    """Candidate and input windows are built in the order used in the question."""
    definition = case.definition
    candidates = {} if definition.candidates is None else _records(case, definition.candidates)
    return CaseRecords(_records(case, definition.windows), candidates)


def _records(case: Case[WindowTaskDef], key: str) -> dict[str, TimedRecord]:
    """Windows are built from the named frames in the case.

    Returns:
        Records keyed by their labels in the question.

    Raises:
        TimeNetConnectorError: If the frame names differ from those in the question.
    """
    names = WINDOW_NAMES[key]
    windows = case.payload[key]
    if set(windows) != set(names.values()):
        raise TimeNetConnectorError(f"{case.id}: expected {list(names.values())} in {key}, found {list(windows)}")
    return {
        label: frame_record(case, name, {(key, name): windows[name]}, _LAYOUT, subject=case.subject())
        for label, name in names.items()
    }
