"""Find the continuous recordings of a device from the two clocks of its readings.

The creation time has the exact distance between readings, but its clock is not reliable across breaks. On
most Galaxy phones and Gear watches it stops while the device sleeps, and on the Nexus phones it is set
forward and back by up to a second. The arrival time comes from a clock that all devices share, but readings
often arrive in groups. A recording therefore ends where the creation time jumps, or where the delay between
the two times changes for good.
"""

from collections.abc import Iterator
from dataclasses import dataclass, replace

import numpy as np

from timenet_connectors.datasets.uci.hhar.devices import Delivery, Device, Sensor
from timenet_connectors.datasets.uci.hhar.source_data import SensorLog


_NS_PER_US = 1_000
_NS_PER_MS = 1_000_000
_NS_PER_S = 1_000_000_000

MAX_GAP_US = 1_000_000
"""The longest time without a reading inside a recording. Longer gaps are pauses, mostly of 4 to 6 seconds."""
_MAX_DELAY_CHANGE_NS = 50 * _NS_PER_MS
"""How much the delay can change inside a recording."""
_DELAY_WINDOW_NS = 5 * _NS_PER_S
"""How much time before and after a step shows the delay there. The fastest reading in that time counts,
because readings can be held back for up to a few seconds and then arrive together."""


@dataclass(frozen=True)
class Stretch:
    """Consecutive readings of one sensor without a break."""

    log: SensorLog
    first: int
    """The ``Index`` of the first reading."""
    stop: int
    """The ``Index`` after the last reading."""
    delay_ns: int
    """The arrival time minus the creation time of the reading that arrived fastest. The value is 0 for
    readings that were sent in batches, because their delay is not known."""

    @property
    def creation_ns(self) -> np.ndarray:
        """The creation time of each reading."""
        return self.log.creation_ns[self.first : self.stop]

    @property
    def start_ns(self) -> int:
        """The creation time of the first reading."""
        return int(self.creation_ns[0])

    @property
    def end_ns(self) -> int:
        """The creation time of the last reading."""
        return int(self.creation_ns[-1])

    def runs_with(self, other: "Stretch") -> bool:
        """Tell whether the readings of another sensor overlap with these, on a clock with the same delay."""
        overlap = self.start_ns <= other.end_ns and other.start_ns <= self.end_ns
        return overlap and abs(self.delay_ns - other.delay_ns) <= _MAX_DELAY_CHANGE_NS

    def split(self, creation_ns: int) -> "tuple[Stretch | None, Stretch | None]":
        """Split the readings at a creation time.

        Returns:
            The readings before that time and the readings from that time on, or ``None`` where there are none.
        """
        middle = self.first + int(np.searchsorted(self.creation_ns, creation_ns))
        return (
            replace(self, stop=middle) if middle > self.first else None,
            replace(self, first=middle) if middle < self.stop else None,
        )


@dataclass(frozen=True)
class ActivityRun:
    """Consecutive readings with the same activity, in microseconds after the start of the recording."""

    activity: str
    start_us: int
    end_us: int
    """The first microsecond after the last reading."""


@dataclass(frozen=True)
class DeviceRecording:
    """One continuous recording of a device, with the readings of each sensor."""

    stretches: dict[Sensor, Stretch]

    @property
    def main_stretch(self) -> Stretch:
        """The readings of the accelerometer, or of the gyroscope if the accelerometer has none."""
        return self.stretches.get(Sensor.ACCELEROMETER) or self.stretches[Sensor.GYROSCOPE]

    @property
    def participant(self) -> str:
        """The participant who wore the device."""
        return self.main_stretch.log.participant

    @property
    def device(self) -> Device:
        """The device."""
        return self.main_stretch.log.device

    @property
    def start_ns(self) -> int:
        """The creation time of the first reading."""
        return min(stretch.start_ns for stretch in self.stretches.values())

    @property
    def arrival_start_us(self) -> int:
        """The time of the first reading on the arrival clock, in Unix microseconds and without the delay."""
        return (self.start_ns + min(stretch.delay_ns for stretch in self.stretches.values())) // _NS_PER_US

    def get_offsets_us(self, sensor: Sensor) -> np.ndarray:
        """Return the time of each reading of a sensor, in microseconds after the start of the recording."""
        return (self.stretches[sensor].creation_ns - self.start_ns) // _NS_PER_US

    def find_activity_runs(self) -> Iterator[ActivityRun]:
        """Find the stretches of time with one activity.

        The labels were set by arrival time, so the two sensors can change their label a few readings apart.
        The label of the accelerometer counts if it has readings.

        Yields:
            The runs in time order. Time without an activity is in no run.
        """
        stretch = self.main_stretch
        labels = stretch.log.labels[stretch.first : stretch.stop]
        offsets_us = self.get_offsets_us(stretch.log.sensor)
        changes = np.flatnonzero(np.diff(labels)) + 1
        for start, stop in zip([0, *changes], [*changes, len(labels)], strict=True):
            activity = stretch.log.get_activity(stretch.first + start)
            if activity is not None:
                yield ActivityRun(activity, start_us=int(offsets_us[start]), end_us=int(offsets_us[stop - 1]) + 1)

    def can_join(self, other: "DeviceRecording") -> bool:
        """Tell whether another recording has the readings of the other sensor at the same time."""
        if self.stretches.keys() & other.stretches.keys():
            return False
        return all(own.runs_with(added) for own in self.stretches.values() for added in other.stretches.values())

    def extend(self, stretch: Stretch) -> "list[DeviceRecording]":
        """Add the next stretch of a sensor, if the clock of this recording kept running until then.

        Returns:
            This recording with the stretch, or this recording and the one that starts with the stretch.
        """
        sensor = stretch.log.sensor
        known = self.stretches.get(sensor)
        others = {name: other for name, other in self.stretches.items() if name is not sensor}
        separate = [self, DeviceRecording({sensor: stretch})]
        clock_kept_running = [
            stretch.start_ns <= other.end_ns and abs(stretch.delay_ns - other.delay_ns) <= _MAX_DELAY_CHANGE_NS
            for other in others.values()
        ]
        if not others or not all(clock_kept_running):
            return separate
        if known is None:
            return [DeviceRecording({**others, sensor: stretch})]
        if known.stop != stretch.first:
            return separate
        if stretch.start_ns >= known.end_ns:
            joined = replace(known, stop=stretch.stop, delay_ns=min(known.delay_ns, stretch.delay_ns))
            return [DeviceRecording({**others, sensor: joined})]
        if any(stretch.start_ns > other.end_ns - _MAX_DELAY_CHANGE_NS for other in others.values()):
            return separate
        # The clock was set back by less than the time between two readings, so only one sensor shows it.
        parts = {name: other.split(stretch.start_ns) for name, other in others.items()}
        return [
            DeviceRecording({sensor: known, **{name: before for name, (before, _) in parts.items() if before}}),
            DeviceRecording({sensor: stretch, **{name: after for name, (_, after) in parts.items() if after}}),
        ]


def find_recordings(logs: list[SensorLog]) -> list[DeviceRecording]:
    """Find the continuous recordings of one device during the session of one participant.

    A pause of only one sensor does not end a recording, because the other sensor shows that the clock
    kept running.

    Args:
        logs: The log of each sensor of the device.

    Returns:
        The recordings in time order. Each reading is in exactly one of them.
    """
    stretches = [stretch for log in logs for stretch in _split_at_breaks(log)]
    recordings: list[DeviceRecording] = []
    for stretch in sorted(stretches, key=lambda stretch: stretch.start_ns + stretch.delay_ns):
        if recordings:
            recordings[-1:] = recordings[-1].extend(stretch)
        else:
            recordings.append(DeviceRecording({stretch.log.sensor: stretch}))
    return _join_sensors(recordings)


def _join_sensors(recordings: list[DeviceRecording]) -> list[DeviceRecording]:
    """Join the two sensors of a recording if a short recording came between them.

    On the Nexus phones, a single reading can have a clock of its own. It becomes a recording, and the readings of
    the other sensor that follow it then find that one as the last recording, and not the one they belong to.

    Args:
        recordings: The recordings in time order.

    Returns:
        The recordings in time order, with the same readings.
    """
    joined: list[DeviceRecording] = []
    for recording in recordings:
        for position, earlier in enumerate(joined):
            if earlier.can_join(recording):
                joined[position] = DeviceRecording({**earlier.stretches, **recording.stretches})
                break
        else:
            joined.append(recording)
    return joined


def _split_at_breaks(log: SensorLog) -> Iterator[Stretch]:
    """Split a log where its creation time runs backwards or jumps, or where the delay changes for good.

    Yields:
        The parts in the order of the log.
    """
    in_batches = log.delivery is Delivery.IN_BATCHES
    delays = log.arrival_ms * _NS_PER_MS - log.creation_ns
    steps = np.diff(log.creation_ns)
    is_jump = (steps < 0) | (steps > MAX_GAP_US * _NS_PER_US)
    candidates = is_jump
    if not in_batches:
        # The arrival clock is sometimes set back shortly after a pause. That does not end a recording.
        is_delay_step = (np.abs(np.diff(delays)) > _MAX_DELAY_CHANGE_NS) & (np.diff(log.arrival_ms) >= 0)
        candidates = is_jump | is_delay_step
    first = 0
    for last in np.flatnonzero(candidates).tolist():
        if last < first:
            continue
        stop = last + 1 if is_jump[last] else _find_changed_delay(log, delays, first, last)
        if stop is not None:
            yield Stretch(log, first, stop, delay_ns=0 if in_batches else int(delays[first:stop].min()))
            first = stop
    yield Stretch(log, first, len(delays), delay_ns=0 if in_batches else int(delays[first:].min()))


def _find_changed_delay(log: SensorLog, delays: np.ndarray, first: int, last: int) -> int | None:
    """Find where a new recording starts, if the delay after a reading differs from the delay until then.

    Args:
        log: The log.
        delays: The arrival time minus the creation time of each reading.
        first: The first reading of the current recording.
        last: The reading after which the delay changes by more than :data:`_MAX_DELAY_CHANGE_NS`.

    Returns:
        The first reading of the new recording, or ``None`` if the recording continues.
    """
    creation_ns = log.creation_ns
    before = creation_ns[first : last + 1] >= creation_ns[last] - _DELAY_WINDOW_NS
    steps_after = np.diff(creation_ns[last + 1 :])
    # The readings until the clock is set back or 5 seconds have passed.
    is_end = (steps_after < 0) | (creation_ns[last + 2 :] > creation_ns[last + 1] + _DELAY_WINDOW_NS)
    after = delays[last + 1 : last + 2 + (int(np.argmax(is_end)) if is_end.any() else len(is_end))]
    change = after.min() - delays[first : last + 1][before].min()
    if abs(change) <= _MAX_DELAY_CHANGE_NS:
        return None
    is_start = creation_ns[last] - creation_ns[first] < _DELAY_WINDOW_NS
    # A clock that is set forward makes a step in the creation time that is at least as large.
    was_set_forward = log.device.has_adjusted_clock and creation_ns[last + 1] - creation_ns[last] > -0.9 * change
    if change < 0 and is_start and not was_set_forward:
        # The first readings after a pause were held back, so their delay says nothing about the clock.
        return None
    # The last readings before a pause can arrive after it, so the pause is the longest step until the
    # readings arrive with their new delay.
    settled = last + 1 + int(np.argmax(after <= after.min() + _MAX_DELAY_CHANGE_NS))
    return last + int(np.argmax(np.diff(creation_ns[last : settled + 1]))) + 1
