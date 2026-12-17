"""The CHB-MIT seizure detection connector: TimeNet's own tasks on the scalp EEG of physionet/chbmit.

The parent ``physionet/chbmit`` holds only what the release states: one record per EDF file, the
marked seizures, and one exhaustive task per record that asks where they are, with no split. This
dataset imports every record of the parent and adds what the release does not define:

- A split by subject. The release defines none, and the paper that ships with it trains and tests
  one detector per patient. This split asks a model to detect seizures in children it has not
  seen. Each subject is in one split, and chb21 is chb01.
- The localization task of each record again, now with the split of its subject. An import keeps
  the split of a task as it is, so the connector builds the task again from the imported seizure
  annotations, with the same targets and mode.
- One classification task for each whole window, which :mod:`.windows` describes.
"""

from collections.abc import Iterator
from dataclasses import dataclass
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
from timenet_connectors.datasets.physionet.chbmit.connector import SEIZURE_KEY
from timenet_connectors.datasets.timenet.chbmit_seizure_detection.windows import iter_window_tasks


_PARENT = ParentAlias("chbmit")

# Whole subjects, so no child is in two splits. Chosen by hand, as the README describes: validation
# and test each hold four subjects, about 15 % of the 182 seizures, one boy and a spread of ages.
SUBJECT_SPLITS = {
    **dict.fromkeys(("chb03", "chb10", "chb14", "chb23"), Split.VALIDATION),
    **dict.fromkeys(("chb05", "chb08", "chb13", "chb18"), Split.TEST),
    **dict.fromkeys(
        (
            "chb01", "chb02", "chb04", "chb06", "chb07", "chb09", "chb11",
            "chb12", "chb15", "chb16", "chb17", "chb19", "chb20", "chb22",
        ),
        Split.TRAIN,
    ),
}  # fmt: skip


@dataclass(frozen=True)
class _Recording:
    """One imported record with what the parent states on it, and the split of its subject."""

    record: Record
    file_name: str
    # Where the file lies on the timeline of its case. The parent places the files of a case on one
    # shared origin, so a later file starts after 0.
    span: TimeInterval
    # The marked seizures, in onset order, as whole-record intervals on the same timeline.
    seizures: tuple[TimeInterval, ...]
    split: Split


class ChbMitSeizureDetectionConnector(BaseConnector[None]):
    """Connector for ``timenet/chbmit-seizure-detection``, built from ``physionet/chbmit``."""

    def download(self, cache_dir: Path) -> None:
        """Fetch nothing: every input comes from the parent release.

        Args:
            cache_dir: Not used.
        """

    # ruff: ignore[unused-method-argument] (the parent holds every input; nothing is downloaded)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Import every record of the parent and stream the tasks of each, with its split.

        Args:
            source: Not used.
            context: The opened ``physionet/chbmit`` parent, under the alias ``chbmit``.

        Returns:
            The dataset: the imported records and a task stream of about 0.9 million tasks.
        """
        parent = context.parents[_PARENT]
        dataset = TimeFDataset(metadata=self.metadata())
        parent_ids = [record.id for record in parent.iter_records(with_annotations=False)]
        imported = dataset.import_from(parent, records=parent_ids)
        recordings = [_read_recording(imported.records[parent_id]) for parent_id in parent_ids]
        dataset.set_task_stream(
            [TemporalLocalizationTask, ClassificationTask],
            lambda: _iter_tasks(recordings),
        )
        return dataset


def _read_recording(record: Record) -> _Recording:
    """Read the seizures and the subject that the parent states on one record.

    Returns:
        The record with its seizures and the split of its subject.

    Raises:
        TimeNetConnectorError: If the record names no file, does not start on a whole second, names no single
            subject, names a subject with no split, or holds a seizure annotation that spans no time
            interval or does not start and end on a whole second.
    """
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
    for one in record.annotations:
        if one.key != SEIZURE_KEY:
            continue

        if not isinstance(one.span, TimeInterval):
            raise TimeNetConnectorError(f"{file_name}: a seizure annotation of the parent spans {one.span!r}")
        # The windows are whole seconds, and so must the marks be, or a seizure could cover part of a
        # window that its seizure_overlap rounds down to 0 s.
        if one.span.start_us % US_PER_S or one.span.end_us % US_PER_S:
            raise TimeNetConnectorError(
                f"{file_name}: a seizure of the parent does not start and end on a whole second, got {one.span!r}"
            )
        seizures.append(one.span)
    return _Recording(record=record, file_name=file_name, span=span, seizures=tuple(seizures), split=split)


def _iter_tasks(recordings: list[_Recording]) -> Iterator[Task]:
    """Give the tasks of every record: where its seizures are, then one task for each window.

    The writer calls the stream more than once, so the caller wraps this in a callable that gives
    a fresh iterator each time.

    Yields:
        The tasks, one record at a time.
    """
    for one in recordings:
        yield TemporalLocalizationTask(
            inputs=[one.record], targets=one.seizures, mode=LocalizationMode.EXHAUSTIVE, split=one.split
        )
        yield from iter_window_tasks(one.record, one.seizures, file_name=one.file_name, span=one.span, split=one.split)


CONNECTOR = ChbMitSeizureDetectionConnector
