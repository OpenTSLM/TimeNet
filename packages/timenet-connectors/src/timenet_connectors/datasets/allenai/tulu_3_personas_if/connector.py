"""The Tülu 3 personas connector: text-only instructions with one to three constraints on the answer.

Source repo ``allenai/tulu-3-sft-personas-instruction-following``. Each row holds one user message and one
assistant message. It becomes one :class:`~timenet.types.AnswerTask` without input Records.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Literal

from timenet.dataset import TimeFDataset
from timenet.types import AnswerTask, Split
from timenet.types.metadata_fields import NonEmptyText
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, ParquetDataReader


class _UserMessage(DataRow):
    """The instruction of a conversation."""

    role: Literal["user"]
    content: NonEmptyText


class _AssistantMessage(DataRow):
    """The reply to the instruction."""

    role: Literal["assistant"]
    content: NonEmptyText


class _LabeledConversation(DataRow):
    """A source row: one user message, one assistant message, and the labels of the constraints."""

    id: NonEmptyText
    messages: tuple[_UserMessage, _AssistantMessage]
    constraints: list[NonEmptyText]


class Tulu3PersonasIFConnector(
    BaseHuggingFaceConnector,
    hf_repo="allenai/tulu-3-sft-personas-instruction-following",
    source_revision="fe0c7d350c9b4542b8d829a6f1daa1c259f0ba0e",
    source_files={Split.TRAIN.value: "data/train-00000-of-00001.parquet"},
):
    """Connector for the Hub repo ``allenai/tulu-3-sft-personas-instruction-following``."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one training task per row.

        Args:
            files: The parquet file of the train split.

        Returns:
            The dataset. It has tasks and no Records.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        # The source also has a `prompt` column, which repeats the user message.
        reader = ParquetDataReader(
            files[Split.TRAIN.value], _LabeledConversation, selected_columns=("id", "messages", "constraints")
        )
        for conversation in reader.iter_rows():
            instruction, reply = conversation.messages
            dataset.add_task(
                AnswerTask(
                    prompt=instruction.content,
                    targets=reply.content,
                    split=Split.TRAIN,
                    metadata=conversation.model_dump(include={"id", "constraints"}),
                )
            )
        return dataset


CONNECTOR = Tulu3PersonasIFConnector
