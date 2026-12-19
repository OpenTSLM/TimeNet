"""Build HARESPOD's ranking windows and pairing candidates."""

from typing import NamedTuple

from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import FrameLayout, TimedRecord, frame_record
from timenet_connectors.datasets.yang_ai_lab.hearts_harespod.release import CANDIDATE_KEYS, COLUMN_SPECS, WINDOW_NAMES


_LAYOUT = FrameLayout(COLUMN_SPECS, ("timestamp",), ("timestamp_min",))


class CaseRecords(NamedTuple):
    """The input windows and pairing candidates of a HARESPOD case."""

    inputs: dict[str, TimedRecord]
    candidates: dict[str, TimedRecord]


def case_records(case: Case) -> CaseRecords:
    """Expand the case's input and candidate frame dictionaries.

    Returns:
        Input and candidate records in question order.
    """
    input_key = str(case.definition.inputs[0])
    candidate_key = CANDIDATE_KEYS.get(case.task)
    return CaseRecords(_records(case, input_key), {} if candidate_key is None else _records(case, candidate_key))


def _records(case: Case, key: str) -> dict[str, TimedRecord]:
    """Build the named windows in one frame dictionary.

    Returns:
        Records keyed by the labels used in answers.

    Raises:
        TimeFFormatError: If the available windows differ from the question.
    """
    names = WINDOW_NAMES[key]
    windows = case.payload[key]
    if set(windows) != set(names.values()):
        raise TimeFFormatError(f"{case.id}: expected {list(names.values())} in {key}, found {list(windows)}")
    return {
        label: frame_record(case, name, {(key, name): windows[name]}, _LAYOUT, subject=case.subject())
        for label, name in names.items()
    }
