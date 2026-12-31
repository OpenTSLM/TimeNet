"""The CHB-MIT seizure detection connector, built on the parent release ``physionet/chbmit``.

It adds windowed classification tasks, and assigns existing and new tasks to a split,
making sure subjects stay in one split only.
"""

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
import itertools
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    US_PER_S,
    ClassificationTask,
    LocalizationMode,
    Split,
    Task,
    TemporalLocalizationTask,
    TimeInterval,
    read_value,
)
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.windows import iter_window_tasks


# The annotation key of a marked seizure in the parent release. Named here, not imported from the
# parent connector, so that this connector does not load the parent's EDF code.
_SEIZURE_KEY = "seizure"

# The question of the parent's localization task, which this dataset asks again.
_SEIZURE_PROMPT = "When do seizures occur in this recording?"

# Whole subjects, so no child is in two splits. Chosen by hand, as the README describes: validation
# and test each hold four subjects, about 15 % of the 182 seizures, one boy and a spread of ages.
# A literal with one line per subject, so ruff refuses a subject that is given twice.
SUBJECT_SPLITS = {
    "chb03": Split.VALIDATION,
    "chb10": Split.VALIDATION,
    "chb14": Split.VALIDATION,
    "chb23": Split.VALIDATION,
    "chb05": Split.TEST,
    "chb08": Split.TEST,
    "chb13": Split.TEST,
    "chb18": Split.TEST,
    "chb01": Split.TRAIN,
    "chb02": Split.TRAIN,
    "chb04": Split.TRAIN,
    "chb06": Split.TRAIN,
    "chb07": Split.TRAIN,
    "chb09": Split.TRAIN,
    "chb11": Split.TRAIN,
    "chb12": Split.TRAIN,
    "chb15": Split.TRAIN,
    "chb16": Split.TRAIN,
    "chb17": Split.TRAIN,
    "chb19": Split.TRAIN,
    "chb20": Split.TRAIN,
    "chb22": Split.TRAIN,
}


@dataclass(frozen=True)
class _Recording:
    """One imported record with what the parent states on it, and the split of its subject."""

    record: Record
    file_name: str
    # Where the file lies on the timeline of its case. The parent places the files of a case on one
    # shared origin, so a later file starts after 0.
    recording_span: TimeInterval
    # The marked seizures, in onset order, as whole-record intervals on the same timeline.
    seizures: tuple[TimeInterval, ...]
    split: Split


class ChbMitSeizureDetectionConnector(BaseConnector[None]):
    """Connector for ``timenet/chbmit-seizure-detection``, built from ``physionet/chbmit``."""

    def download(self, cache_dir: Path) -> None:
        """Fetch nothing: every input comes from the parent release."""

    # ruff: ignore[unused-method-argument] (the parent holds every input; nothing is downloaded)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Import every record of the parent that names its subject, and stream the tasks of each, with its split."""
        parent = context.parents[ParentAlias("chbmit")]
        dataset = TimeFDataset(metadata=self.metadata())
        # The parent names no subject for chb24, so no split can hold it safely.
        parent_ids = [
            record.id
            for record in parent.iter_records()
            if any(annotation.key == "subject_ids" for annotation in record.annotations)
        ]
        imported = dataset.import_from(parent, records=parent_ids)
        recordings = [_read_recording(imported.records[parent_id]) for parent_id in parent_ids]
        dataset.set_task_stream(
            [TemporalLocalizationTask, ClassificationTask],
            lambda: _iter_tasks(recordings),
        )
        return dataset


def _read_recording(record: Record) -> _Recording:
    """Read the seizures and the subject that the parent states on one record."""
    file_name = record.metadata.get("file_name")
    if not isinstance(file_name, str):
        raise TimeNetConnectorError(f"parent record {record.id} names no file, got {file_name!r}")

    span = record.time_span
    # The windows start at the file start and the marks are whole seconds, so the file start must be
    # one too, or the overlap of a window could fall between whole seconds.
    if not isinstance(span, TimeInterval) or span.start_us % US_PER_S:
        raise TimeNetConnectorError(
            f"{file_name}: the parent record does not span its file from a whole second, got {span!r}"
        )

    subject_values = [read_value(one.value) for one in record.annotations if one.key == "subject_ids"]
    match subject_values:
        case [[str() as subject]]:
            pass
        case _:
            raise TimeNetConnectorError(
                f"{file_name}: the parent record names no single subject, got {subject_values!r}"
            )

    split = SUBJECT_SPLITS.get(subject)
    if split is None:
        raise TimeNetConnectorError(f"{file_name}: subject {subject!r} has no split")

    seizures = []
    for annotation in record.annotations:
        if annotation.key != _SEIZURE_KEY:
            continue

        if not isinstance(annotation.span, TimeInterval):
            raise TimeNetConnectorError(f"{file_name}: a seizure annotation of the parent spans {annotation.span!r}")
        # The windows are whole seconds, and so must the marks be, or a seizure could cover part of a
        # window that its seizure_overlap rounds down to 0 s.
        if annotation.span.start_us % US_PER_S or annotation.span.end_us % US_PER_S:
            raise TimeNetConnectorError(
                f"{file_name}: a seizure of the parent does not start and end on a whole second, got {annotation.span!r}"
            )
        seizures.append(annotation.span)
    _check_seizure_intervals_dont_overlap(file_name, seizures)
    return _Recording(record=record, file_name=file_name, recording_span=span, seizures=tuple(seizures), split=split)


def _check_seizure_intervals_dont_overlap(file_name: str, seizures: Sequence[TimeInterval]) -> None:
    """Refuse seizures of one recording that overlap, because a window would count their shared time twice."""
    ordered = sorted(seizures, key=lambda seizure: seizure.start_us)
    for earlier, later in itertools.pairwise(ordered):
        if later.start_us < earlier.end_us:
            raise TimeNetConnectorError(f"{file_name}: the parent seizures {earlier!r} and {later!r} overlap")


def _iter_tasks(recordings: list[_Recording]) -> Iterator[Task]:
    """Give the tasks of every record: where its seizures are, then one task for each window.

    The writer calls the stream more than once, so the caller wraps this in a callable that gives
    a fresh iterator each time.

    Yields:
        The tasks, one record at a time.
    """
    for recording in recordings:
        yield TemporalLocalizationTask(
            inputs=[recording.record],
            prompt=_SEIZURE_PROMPT,
            targets=recording.seizures,
            mode=LocalizationMode.EXHAUSTIVE,
            split=recording.split,
        )
        yield from iter_window_tasks(
            recording.record,
            recording.seizures,
            file_name=recording.file_name,
            span=recording.recording_span,
            split=recording.split,
        )


CONNECTOR = ChbMitSeizureDetectionConnector
