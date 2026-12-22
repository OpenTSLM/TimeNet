"""The OpenSQA source revision, file list, and expected conversion counts."""

from dataclasses import dataclass


REPOSITORY = "BASH-Lab/OpenSQA"
"""The source dataset on Hugging Face."""

REVISION = "ed16a14854a531ba9e71a6786e92a8f427b06b95"
"""The pinned commit of the OpenSQA source."""


@dataclass(frozen=True, slots=True)
class ReleaseFile:
    """The source version and expected contents of a training JSONL file."""

    path: str
    corpus: str
    version: str
    rows: int
    qa_tasks: int

    @property
    def max_qa_pairs(self) -> int:
        """The number of question-answer pairs requested per row.

        Returns:
            Ten for v1 rows and five for v2 rows.
        """
        return 10 if self.version == "v1" else 5


FILES = (
    ReleaseFile("data/train_hhar_v1-00000-of-00001.jsonl", "hhar", "v1", 9_166, 88_961),
    ReleaseFile("data/train_hhar_v2-00000-of-00001.jsonl", "hhar", "v2", 9_166, 45_825),
    ReleaseFile("data/train_motion_v1-00000-of-00001.jsonl", "motion", "v1", 4_534, 44_162),
    ReleaseFile("data/train_motion_v2-00000-00001.jsonl", "motion", "v2", 4_534, 22_650),
    ReleaseFile("data/train_pamap2_v2-00000-of-00001.jsonl", "pamap2", "v2", 9_672, 48_345),
    ReleaseFile("data/train_shoaib_v1-00000-of-00001.jsonl", "shoaib", "v1", 10_500, 101_972),
    ReleaseFile("data/train_shoaib_v2-00000-of-00001.jsonl", "shoaib", "v2", 10_500, 52_480),
    ReleaseFile("data/train_uci_v1-00000-of-00001.jsonl", "uci", "v1", 2_088, 20_343),
    ReleaseFile("data/train_uci_v2-00000-of-00001.jsonl", "uci", "v2", 2_088, 10_440),
)
"""Training files in conversion order, with their expected row counts."""

RECORDS = 35_960
"""The total number of distinct sensor windows across the source versions."""

CAPTION_TASKS = sum(source.rows for source in FILES)
"""The number of caption tasks, one per source row."""

QA_TASKS = sum(source.qa_tasks for source in FILES)
"""The number of complete question-answer pairs in the generated text."""

ANSWER_TASKS = CAPTION_TASKS + QA_TASKS
"""The combined count of caption and question-answer tasks."""
