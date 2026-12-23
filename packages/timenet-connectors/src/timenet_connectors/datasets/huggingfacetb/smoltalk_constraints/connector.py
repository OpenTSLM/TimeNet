"""The SmolTalk constraints connector: text-only instructions with precise constraints on the answer.

Source repo ``HuggingFaceTB/smoltalk``, config ``smol-constraints``. Each row holds one user message and one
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


class _SingleTurnConversation(DataRow):
    """A source row: exactly one user message, then one assistant message."""

    messages: tuple[_UserMessage, _AssistantMessage]


class SmolTalkConstraintsConnector(
    BaseHuggingFaceConnector,
    hf_repo="HuggingFaceTB/smoltalk",
    source_revision="5feaf2fd3ffca7c237fc38d1861bc30365d48ffa",
    source_files={
        Split.TRAIN.value: "data/smol-constraints/train-00000-of-00001.parquet",
        Split.TEST.value: "data/smol-constraints/test-00000-of-00001.parquet",
    },
):
    """Connector for the ``smol-constraints`` config of the Hub repo ``HuggingFaceTB/smoltalk``."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one task per row, in the split that the source publishes the row in.

        Args:
            files: The parquet file of each source split.

        Returns:
            The dataset. It has tasks and no Records.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for split_name, path in files.items():
            for conversation in ParquetDataReader(path, _SingleTurnConversation).iter_rows():
                instruction, reply = conversation.messages
                dataset.add_task(AnswerTask(prompt=instruction.content, targets=reply.content, split=Split(split_name)))
        return dataset


CONNECTOR = SmolTalkConstraintsConnector
