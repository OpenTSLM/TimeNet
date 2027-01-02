"""Choose the windows that the tasks show, by the rules that README.md states.

A hash picks each length and each start, so every build from the same parent release gives the same windows.
All times are in microseconds from the start of the recording.
"""

from collections.abc import Sequence
from enum import StrEnum
import hashlib
import math

from timenet.types import US_PER_S, TimeInterval


_RECORDING_US = 60 * US_PER_S
"""The length of every STEAD recording."""

_FADE_US = 3 * US_PER_S // 2
"""How much of the start and the end of a recording no window shows. Most earthquake recordings fade in from 0
there, and a window that starts early mostly holds only the P arrival, so the fade would give the answer away."""

_NOISE_FADE_US = 3 * US_PER_S
"""The same for noise recordings, whose fade is longer. It would show that no wave arrives."""

RECORDING_WITHOUT_FADES = TimeInterval.micros(_NOISE_FADE_US, _RECORDING_US - _NOISE_FADE_US)
"""What a task that asks for earthquake or noise shows. It is the same for both, or its length would tell them apart."""

WINDOW_LENGTHS_US = tuple(seconds * US_PER_S for seconds in range(5, 16))
"""The possible window lengths: 5 to 15 whole seconds."""

NOISE_WINDOWS_PER_RECORDING = 3
"""The number of windows in a noise recording. Each lies in its own third of it, so none overlap."""

_EDGE_MARGIN_US = US_PER_S // 2
"""The shortest time between an arrival and an edge of a window."""

_LATEST_START_AFTER_S_US = 5 * US_PER_S
"""How long after the S arrival a window can start."""

_SAMPLE_US = US_PER_S // 100
"""The time between two samples. Every window starts on a sample."""


class Wave(StrEnum):
    """A seismic wave whose arrival STEAD marks. The value is the label that a task targets."""

    P = "P"
    S = "S"


ArrivingWaves = tuple[Wave, ...]
"""The waves that arrive in a window, in the order of ``Wave``. Empty if none does."""


def pick_index(count: int, *key: object) -> int:
    """Pick a number from 0 to ``count - 1`` from a hash of the key, so that every build picks the same one."""
    digest = hashlib.blake2b("/".join(map(str, key)).encode(), digest_size=8).digest()
    return int.from_bytes(digest) % count


def pick_window(start_ranges: Sequence[range], length_us: int, *key: object) -> TimeInterval:
    """Pick one window from all possible starts, each with the same chance."""
    index = pick_index(sum(map(len, start_ranges)), *key)
    for starts in start_ranges:
        if index < len(starts):
            return TimeInterval.micros(starts[index], starts[index] + length_us)
        index -= len(starts)
    raise AssertionError("the index is below the number of starts")


def find_starts_around_arrival(arrival_us: int, length_us: int) -> range:
    """Find the starts of the windows that hold an arrival."""
    return _starts_between(arrival_us + _EDGE_MARGIN_US - length_us, arrival_us - _EDGE_MARGIN_US, length_us)


def find_starts_by_answer(p_us: int, s_us: int, length_us: int) -> dict[ArrivingWaves, tuple[range, ...]]:
    """Find the starts of the windows of one length, by the waves that arrive in the window.

    Args:
        p_us: When the P wave arrives.
        s_us: When the S wave arrives, after the P wave.
        length_us: The length of the windows.

    Returns:
        The starts for each answer that the recording can give. An answer that it cannot give is missing.
    """
    after_p_us, after_s_us = p_us + _EDGE_MARGIN_US, s_us + _EDGE_MARGIN_US
    # The latest starts of a window that ends before the arrival.
    before_p_us, before_s_us = (arrival_us - _EDGE_MARGIN_US - length_us for arrival_us in (p_us, s_us))
    around_p, around_s = (find_starts_around_arrival(arrival_us, length_us) for arrival_us in (p_us, s_us))
    starts_by_answer: dict[ArrivingWaves, tuple[range, ...]] = {
        (): (
            _starts_between(_FADE_US, before_p_us, length_us),
            _starts_between(after_p_us, before_s_us, length_us),
            _starts_between(after_s_us, s_us + _LATEST_START_AFTER_S_US, length_us),
        ),
        (Wave.P,): (_starts_between(around_p.start, min(around_p.stop - 1, before_s_us), length_us),),
        (Wave.S,): (_starts_between(max(around_s.start, after_p_us), around_s.stop - 1, length_us),),
        (Wave.P, Wave.S): (_starts_between(around_s.start, around_p.stop - 1, length_us),),
    }
    return {waves: ranges for waves, ranges in starts_by_answer.items() if any(ranges)}


def pick_length_with_most_answers(p_us: int, s_us: int, *key: object) -> int:
    """Pick one of the window lengths with which the recording can give the most answers."""
    counts = [len(find_starts_by_answer(p_us, s_us, length_us)) for length_us in WINDOW_LENGTHS_US]
    best_lengths_us = [
        length_us for length_us, count in zip(WINDOW_LENGTHS_US, counts, strict=True) if count == max(counts)
    ]
    return best_lengths_us[pick_index(len(best_lengths_us), *key)]


def find_noise_starts(position: int, length_us: int) -> range:
    """Find the starts of a noise window in its part of the recording, by its position from 0."""
    part_us = (_RECORDING_US - 2 * _NOISE_FADE_US) // NOISE_WINDOWS_PER_RECORDING
    part_start_us = _NOISE_FADE_US + position * part_us
    return _starts_between(part_start_us, part_start_us + part_us - length_us, length_us)


def _starts_between(earliest_us: int, latest_us: int, length_us: int) -> range:
    """Give the samples in a time range at which a window can start and still lie between the fades."""
    first_us = math.ceil(max(_FADE_US, earliest_us) / _SAMPLE_US) * _SAMPLE_US
    return range(first_us, min(latest_us, _RECORDING_US - _FADE_US - length_us) + 1, _SAMPLE_US)
