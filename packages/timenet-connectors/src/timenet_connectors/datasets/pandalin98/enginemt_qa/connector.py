"""Convert EngineMT-QA files into records and tasks.

Single-row questions use one row. Multi-row questions join the first 60 steps of each of 10 rows, as the
authors' model reads them.
"""

from collections.abc import Iterator, Mapping
from enum import StrEnum, unique
from pathlib import Path

from timenet.dataset import Record, TimeFDataset
from timenet.json import JsonValue
from timenet.types import Annotation, AnswerTask, ClassificationTask, Task
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.pandalin98.enginemt_qa.questions import (
    QUESTION_ANSWER_SOURCE_FILES,
    RowGroupIds,
    SourceFile,
    TaskMetadataKey,
    iter_line_pairs,
    summarize_question_answer_files,
)
from timenet_connectors.datasets.pandalin98.enginemt_qa.signals import (
    SignalsReader,
    build_joined_record,
    build_row_record,
    count_validated_signal_rows,
    unpadded_row_lengths,
)


@unique
class _AnnotationKey(StrEnum):
    """Keys of the dataset annotations that list the pairs and lines without a task."""

    UNLABELLED_PAIRS = "unlabelled_pairs"
    TEST_LINES_IN_TRAIN = "test_lines_in_train"


class EngineMTQAConnector(
    BaseHuggingFaceConnector,
    hf_repo="pandalin98/EngineMT-QA",
    source_revision="ea2051a15512212976c22c1a075ec549c7d48eef",
    source_files={source_file.value: source_file.file_name for source_file in SourceFile},
):
    """Build EngineMT-QA from a fixed version of its Hugging Face files."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Convert the downloaded files into lazy Records and a stream of tasks."""
        signals_path = files[SourceFile.SIGNALS]
        n_rows = count_validated_signal_rows(signals_path)
        summary = summarize_question_answer_files(files, n_rows)
        grouped_rows = {row for rows in summary.row_groups for row in rows}
        lengths = unpadded_row_lengths(signals_path, summary.single_rows.keys() | grouped_rows)
        reader = SignalsReader(signals_path, lengths)
        records_by_row_ids: dict[RowGroupIds, Record] = {
            (row,): build_row_record(row, lengths[row], reader) for row in summary.single_rows
        }
        records_by_row_ids |= {rows: build_joined_record(rows, lengths, reader) for rows in summary.row_groups}

        unlabelled_pairs: list[JsonValue] = [location.metadata for location in summary.unlabelled]
        copied_lines: list[JsonValue] = list(summary.test_lines_in_train)
        annotations = [
            Annotation(
                _AnnotationKey.UNLABELLED_PAIRS,
                value=len(unlabelled_pairs),
                description="How many closed pairs have an empty published answer. They are missing labels and have no task.",
                metadata={"pairs": unlabelled_pairs},
            ),
            Annotation(
                _AnnotationKey.TEST_LINES_IN_TRAIN,
                value=len(copied_lines),
                description="How many train lines copy a test line. Their pairs have no task.",
                metadata={TaskMetadataKey.SOURCE_FILE: SourceFile.TRAIN.file_name, "source_lines": copied_lines},
            ),
        ]
        dataset = TimeFDataset(metadata=self.metadata(), annotations=annotations)
        for record in records_by_row_ids.values():
            dataset.add_record(record)

        copied_line_numbers = set(summary.test_lines_in_train)

        def iter_tasks() -> Iterator[Task]:
            for source_file in QUESTION_ANSWER_SOURCE_FILES:
                for line_pairs in iter_line_pairs(files[source_file], source_file, n_rows):
                    if source_file is SourceFile.TRAIN and line_pairs[0].location.line in copied_line_numbers:
                        continue
                    for pair in line_pairs:
                        if pair.unanswered_closed_question is None:
                            yield pair.build_task(records_by_row_ids[pair.rows])

        dataset.set_task_stream((AnswerTask, ClassificationTask), iter_tasks)
        return dataset


CONNECTOR = EngineMTQAConnector
