"""The expert labels of 3W: the event type of an instance, its phases, and the operational status of the well.

The source files hold two labels for each second. ``class`` is 0 for normal operation, ``k`` for the
steady phase of event ``k``, and ``k + 100`` for its transient phase. ``state`` is the operational
status of the well.
"""

from dataclasses import dataclass
from enum import StrEnum

import pyarrow as pa
import pyarrow.compute as pc

from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, Label, LabelSet, TimeInterval


NORMAL_CLASS = 0
TRANSIENT_OFFSET = 100


class Phase(StrEnum):
    """What a second of an instance shows."""

    NORMAL = "normal"
    TRANSIENT = "transient"
    """The change from normal operation to the steady phase of the event."""
    STEADY = "steady"


@dataclass(frozen=True)
class Event:
    """One event type of 3W. Normal operation counts as an event type too."""

    code: int
    """The class of the steady phase, which is also the folder that holds the instances of the event."""
    label: Label

    def phase_of(self, class_code: int) -> Phase:
        """Return the phase that a class code stands for in an instance of this event.

        Raises:
            TimeNetConnectorError: If the class belongs to another event.
        """
        if class_code == NORMAL_CLASS:
            return Phase.NORMAL
        if class_code == self.code:
            return Phase.STEADY
        if self.code != NORMAL_CLASS and class_code == self.code + TRANSIENT_OFFSET:
            return Phase.TRANSIENT
        raise TimeNetConnectorError(f"class {class_code} does not belong to {self.label.name!r}")


_BSW = "BSW is the share of basic sediment and water in the produced liquid."
_DHSV = "DHSV is the downhole safety valve."
_PCK = "PCK is the production choke."

EVENTS = (
    Event(NORMAL_CLASS, Label(name="Normal Operation")),
    Event(1, Label(name="Abrupt Increase of BSW", description=_BSW)),
    Event(2, Label(name="Spurious Closure of DHSV", description=_DHSV)),
    Event(3, Label(name="Severe Slugging")),
    Event(4, Label(name="Flow Instability")),
    Event(5, Label(name="Rapid Productivity Loss")),
    Event(6, Label(name="Quick Restriction in PCK", description=_PCK)),
    Event(7, Label(name="Scaling in PCK", description=_PCK)),
    Event(8, Label(name="Hydrate in Production Line")),
    Event(9, Label(name="Hydrate in Service Line")),
)
EVENT_BY_CODE = {event.code: event for event in EVENTS}
EVENT_TYPE = LabelSet([event.label for event in EVENTS], annotations=[Annotation("name", value="event_type")])

WELL_STATUS_BY_CODE = {
    0: "Open",
    1: "Shut-In",
    2: "Flushing Diesel",
    3: "Flushing Gas",
    4: "Bullheading",
    5: "Closed With Diesel",
    6: "Closed With Gas",
    7: "Restart",
    8: "Depressurization",
}
"""The names come from Table 5 of the 3W 2.0.0 paper."""


@dataclass(frozen=True)
class LabelRun:
    """Consecutive seconds that share one label."""

    code: int
    start_s: int
    end_s: int
    """The first second after the run."""

    @property
    def span(self) -> TimeInterval:
        """The run on the timeline of the Record."""
        return TimeInterval.seconds(self.start_s, self.end_s)


def find_label_runs(codes: pa.Array) -> list[LabelRun]:
    """Group consecutive equal labels of a label column with one row per second.

    Returns:
        The runs in time order. Seconds without a label are in no run.
    """
    encoded = pc.call_function("run_end_encode", [codes])
    ends = encoded.run_ends.to_pylist()
    runs = zip(encoded.values.to_pylist(), [0, *ends], ends, strict=False)
    return [LabelRun(code, start, end) for code, start, end in runs if code is not None]
