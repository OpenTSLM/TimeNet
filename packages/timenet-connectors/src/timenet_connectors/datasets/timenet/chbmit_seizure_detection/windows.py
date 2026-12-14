"""The window tasks: does this window of EEG hold a seizure?

The release marks where each seizure starts and ends, and defines no window. Every choice here is
TimeNet's. The tasks are meant to train a model and to check how well it learned, not to compare
with published results, so every split uses the same windows:

- Each window lasts a whole number of seconds from 6 to 10, drawn at random. Shoeb and Guttag
  (ICML 2010) note that electroencephalographers require an abnormality to persist and evolve for
  6 to 10 s before they call it a seizure, and their classifier decides on 6 s of EEG. Varying the
  length within that range shows a model more than one view of the same EEG.
- The next window starts half the length of the previous one later, rounded down to a whole
  second, so neighbouring windows share about half their EEG. A seizure onset then falls at
  different places in different windows. Whole seconds keep each window aligned with the marks,
  which the release states in whole seconds.
- The draws of a file are seeded by its name, so a build gives the same windows each time, in any
  file order.
- A window is ``seizure`` when it overlaps a marked seizure by any amount. Each task states how
  many seconds of its window a seizure covers, in its ``seizure_overlap`` annotation, so a consumer
  can apply a stricter rule. A prompt shows no annotation of the task itself, so it does not give
  the label away.
"""

from collections.abc import Iterator
from enum import StrEnum
from functools import cache
import random
import zlib

from timenet.dataset import Record
from timenet.types import US_PER_S, Annotation, ClassificationTask, Label, LabelSet, Split, TimeInterval
from timenet_connectors.bases.seizures import SEIZURE_KEY, RecordingSeizures


# The shortest and the longest window, in whole seconds.
MIN_WINDOW_S = 6
MAX_WINDOW_S = 10

# The task annotation that states how much of a window a seizure covers.
SEIZURE_OVERLAP_KEY = "seizure_overlap"


class WindowLabel(StrEnum):
    """Whether a window overlaps a marked seizure. The value is the label a task targets."""

    SEIZURE = "seizure"
    NO_SEIZURE = "no seizure"


SEIZURE_WINDOW_LABELS = LabelSet(
    [
        Label(name=WindowLabel.SEIZURE.value, description="The window overlaps a marked seizure by any amount."),
        Label(name=WindowLabel.NO_SEIZURE.value, description="The window overlaps no marked seizure."),
    ],
    annotations=[Annotation("name", value=SEIZURE_KEY)],
)


def label_window(seizures: RecordingSeizures, start_us: int, end_us: int) -> WindowLabel:
    """Give the label of the half-open window ``[start_us, end_us)`` of a recording.

    Returns:
        ``WindowLabel.SEIZURE`` when the window overlaps any marked seizure.
    """
    if any(seizure.overlaps(start_us, end_us) for seizure in seizures.seizures):
        return WindowLabel.SEIZURE

    return WindowLabel.NO_SEIZURE


def measure_seizure_overlap_us(seizures: RecordingSeizures, start_us: int, end_us: int) -> int:
    """Measure how much of the half-open window ``[start_us, end_us)`` the marked seizures cover.

    Returns:
        The covered time, in microseconds. The seizures of a recording do not overlap, so no time
        counts twice.
    """
    return sum(max(0, min(end_us, seizure.end_us) - max(start_us, seizure.start_us)) for seizure in seizures.seizures)


@cache
def _seizure_overlap_annotation(overlap_s: int) -> Annotation:
    """Give the task annotation that states the seizure overlap of a window.

    The cache gives one object per value, so the tasks with the same overlap share its content.

    Returns:
        The annotation.
    """
    return Annotation(
        SEIZURE_OVERLAP_KEY,
        value=overlap_s,
        unit="second",
        description="Seconds of the window that a marked seizure covers.",
    )


def iter_windows(seizures: RecordingSeizures) -> Iterator[TimeInterval]:
    """Give the windows of a recording, as the module docstring describes.

    The first window starts at the recording start. The last one ends before the recording does,
    and the stretch after it, too short for the next drawn length, gets no window.

    Yields:
        Each window, in time order.
    """
    # ruff: ignore[suspicious-non-cryptographic-random-usage] - a reproducible layout, not a secret
    draws = random.Random(zlib.crc32(seizures.recording_id.encode()))
    start_us = 0
    while True:
        length_s = draws.randint(MIN_WINDOW_S, MAX_WINDOW_S)
        end_us = start_us + length_s * US_PER_S
        if end_us > seizures.duration_us:
            return

        yield TimeInterval.micros(start_us, end_us)
        start_us += (length_s // 2) * US_PER_S


def iter_window_tasks(seizures: RecordingSeizures, record: Record, *, split: Split) -> Iterator[ClassificationTask]:
    """Ask, for each window of a recording, whether it holds a seizure.

    A scope covers its window and names no signal, so a model can read any channel.

    Args:
        seizures: The seizures of the recording.
        record: The record that holds the recording.
        split: The split of the tasks.

    Yields:
        One task for each window of :func:`iter_windows`, in time order.
    """
    for window in iter_windows(seizures):
        overlap_us = measure_seizure_overlap_us(seizures, window.start_us, window.end_us)
        yield ClassificationTask(
            inputs=[record],
            targets=label_window(seizures, window.start_us, window.end_us).value,
            label_set=SEIZURE_WINDOW_LABELS,
            scope=window,
            split=split,
            # The marks and the windows are whole seconds, so the overlap is too.
            annotations=[_seizure_overlap_annotation(overlap_us // US_PER_S)],
        )
