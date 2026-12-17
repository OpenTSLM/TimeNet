"""The window tasks: does this window of EEG hold a seizure?

The release marks where each seizure starts and ends, and defines no window. Every choice here is
TimeNet's. The tasks are meant to train a model and to check how well it learned, not to compare
with published results, so every split uses the same windows:

- Each window lasts 6 to 10 whole seconds, and the length varies from window to window. Shoeb and
  Guttag (ICML 2010) note that electroencephalographers require an abnormality to persist and evolve for
  6 to 10 s before they call it a seizure, and their classifier decides on 6 s of EEG. Varying the
  length within that range shows a model more than one view of the same EEG.
- The next window starts half the length of the previous one later, rounded down to a whole
  second, so neighbouring windows share about half their EEG. A seizure onset then falls at
  different places in different windows. Whole seconds keep each window aligned with the marks,
  which the release states in whole seconds.
- The length of the n-th window of a file comes from a hash of the file name and n, not from a
  random generator, so every build gives the same windows, in any file order and on any Python
  version.
- Each task states how many seconds of its window a seizure covers, in its ``seizure_overlap``
  annotation. A window is ``seizure`` when that is not 0, so a seizure that only touches it does
  not count. A consumer can apply a stricter rule with the annotation. A prompt shows no annotation of the task itself, so it does not give
  the label away.
"""

from collections.abc import Iterator, Sequence
from enum import StrEnum
from functools import cache
import hashlib
import itertools

from timenet.dataset import Record
from timenet.types import US_PER_S, Annotation, ClassificationTask, Label, LabelSet, Split, TimeInterval
from timenet_connectors.datasets.physionet.chbmit.connector import SEIZURE_KEY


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


def measure_seizure_overlap_us(seizures: Sequence[TimeInterval], window: TimeInterval) -> int:
    """Measure how much of a window the marked seizures of its recording cover.

    Returns:
        The covered time, in microseconds. The seizures of a recording do not overlap, so no time
        counts twice.
    """
    return sum(
        max(0, min(window.end_us, seizure.end_us) - max(window.start_us, seizure.start_us)) for seizure in seizures
    )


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


def _pick_window_length_s(file_name: str, index: int) -> int:
    """Pick the length of the ``index``-th window of a recording, from a hash of both.

    Returns:
        A whole number of seconds from ``MIN_WINDOW_S`` to ``MAX_WINDOW_S``. The 64 bits of the hash
        make the bias of the modulo too small to matter.
    """
    digest = hashlib.blake2b(f"{file_name}/{index}".encode(), digest_size=8).digest()
    return MIN_WINDOW_S + int.from_bytes(digest) % (MAX_WINDOW_S - MIN_WINDOW_S + 1)


def iter_windows(file_name: str, span: TimeInterval) -> Iterator[TimeInterval]:
    """Give the windows of a recording, as the module docstring describes.

    The first window starts at the recording start. The last one ends before the recording does,
    and the stretch after it, too short for the next picked length, gets no window.

    Args:
        file_name: The name of the file of the recording, which picks the window lengths.
        span: Where the recording lies on the timeline of its record.

    Yields:
        Each window, in time order.
    """
    start_us = span.start_us
    for index in itertools.count():
        length_s = _pick_window_length_s(file_name, index)
        end_us = start_us + length_s * US_PER_S
        if end_us > span.end_us:
            return

        yield TimeInterval.micros(start_us, end_us)
        start_us += (length_s // 2) * US_PER_S


def iter_window_tasks(
    record: Record, seizures: Sequence[TimeInterval], *, file_name: str, span: TimeInterval, split: Split
) -> Iterator[ClassificationTask]:
    """Ask, for each window of a recording, whether it holds a seizure.

    A scope covers its window and names no signal, so a model can read any channel.

    Args:
        record: The record that holds the recording.
        seizures: The marked seizures of the recording, which do not overlap.
        file_name: The name of the file of the recording.
        span: Where the recording lies on the timeline of its record.
        split: The split of the tasks.

    Yields:
        One task for each window of :func:`iter_windows`, in time order.
    """
    for window in iter_windows(file_name, span):
        overlap_us = measure_seizure_overlap_us(seizures, window)
        label = WindowLabel.SEIZURE if overlap_us else WindowLabel.NO_SEIZURE
        yield ClassificationTask(
            inputs=[record],
            targets=label.value,
            label_set=SEIZURE_WINDOW_LABELS,
            scope=window,
            split=split,
            # The marks and the windows are whole seconds (the connector checks the marks), so the
            # overlap is too.
            annotations=[_seizure_overlap_annotation(overlap_us // US_PER_S)],
        )
