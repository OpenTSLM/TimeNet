"""The test cases of the pinned HEARTS release."""

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from string import Template
from typing import Any, TypedDict

from pydantic import TypeAdapter
import yaml

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.json import JsonMapping
from timenet.types import Split
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload


REPO = "yang-ai-lab/HEARTS"
REVISION = "7c18df521ae36cbc6b61e17782f1ac08dc378ea1"

_QUESTIONS = TypeAdapter(dict[str, str]).validate_python(
    yaml.safe_load(Path(__file__).with_name("questions.yaml").read_text(encoding="utf-8"))
)


class TaskFields(TypedDict):
    """The fields that the tasks of all types share."""

    prompt: str
    inputs: tuple[Record, ...]
    split: Split
    metadata: JsonMapping


@dataclass(frozen=True)
class Case:
    """One case file of the release, with its values."""

    folder: str
    """The task folder, such as ``cgmacros/a1c_classification``."""
    index: int
    path: Path
    payload: dict[str, Any]

    @classmethod
    def read_folder(cls, folder: str, directory: Path) -> Iterator["Case"]:
        """Reads the cases of one task folder, in the order of their numbers.

        Args:
            folder: The name of the task folder in the release.
            directory: The local directory that holds the case files.

        Yields:
            The cases.
        """
        for path in sorted(directory.glob("*.pkl"), key=lambda item: int(item.stem)):
            yield cls(folder, int(path.stem), path, load_payload(str(path)))

    @property
    def corpus(self) -> str:
        """The name of the original dataset in the release, such as ``cgmacros``."""
        return self.folder.partition("/")[0]

    @property
    def id(self) -> str:
        """The ID that the records of the case start with."""
        return f"hearts-{self.folder.replace('/', '-')}-{self.index:02d}"

    @property
    def answer(self) -> Any:
        """The expected answer, as the release stores it."""
        return self.payload["GT"]

    def subject(self, key: str = "subject_id") -> str:
        """Reads the ID of a subject.

        Returns:
            The ID as the release gives it.

        Raises:
            TimeNetConnectorError: If the case has no such ID.
        """
        subject = self.payload.get(key)
        if not isinstance(subject, str) or not subject:
            raise TimeNetConnectorError(f"{self.id} has no subject ID in {key!r}")
        return subject

    def task_fields(self, *inputs: Record, **question_values: str) -> TaskFields:
        """Fills the task fields that do not depend on the kind of answer.

        Args:
            inputs: The input records of the task.
            question_values: The values for the placeholders in the question of the task folder.

        Returns:
            The fields, ready to pass to a task class.
        """
        return {
            "prompt": Template(_QUESTIONS[self.folder]).substitute(question_values),
            "inputs": inputs,
            "split": Split.TEST,
            "metadata": {
                "corpus": self.corpus,
                "task": self.folder.partition("/")[2],
                "testcase_idx": self.index,
            },
        }
