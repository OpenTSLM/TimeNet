"""Shared field definitions and prompt templates for the HEARTS release."""

from collections.abc import Mapping
from pathlib import Path
from string import Template
from typing import Annotated

import numpy as np
from pydantic import BeforeValidator, StrictBool, TypeAdapter
from pydantic.dataclasses import dataclass
import yaml

from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, InputModality, LabelSet, Task, TimeSeriesSpec, ureg


REPO = "yang-ai-lab/HEARTS"

REVISION = "7c18df521ae36cbc6b61e17782f1ac08dc378ea1"

ANSWER_KEY = "GT"

US_PER_MINUTE = 60_000_000

BooleanValue = Annotated[
    StrictBool, BeforeValidator(lambda value: value.item() if isinstance(value, np.bool_) else value)
]
"""Boolean values accepted from Python and NumPy."""

AUDIO = TimeSeriesSpec(
    spec_type="audio",
    name="Audio waveform",
    unit_value=ureg.dimensionless,
    dtype="float32",
    modality=InputModality.AUDIO,
)


@dataclass(frozen=True)
class Waveform:
    """The data keys and sampling rate for an audio waveform."""

    keys: tuple[str, ...]
    rate: tuple[str, ...] | int


@dataclass(frozen=True)
class TaskDef:
    """The task type and allowed answers or scalar fields for a case."""

    task_type: type[Task]
    options: tuple[str, ...] = ()
    target_name: str | None = None
    """The name of the answer. For a classification task, it is the name of the label set."""
    fields: tuple[str, ...] = ()


@dataclass(frozen=True, kw_only=True)
class AudioTaskDef(TaskDef):
    """A task definition for cases with one audio waveform as input."""

    waveform: Waveform


def load_prompts(path: Path) -> dict[str, Template]:
    """Prompt templates are read from a connector's YAML file.

    Returns:
        Templates keyed by task directory.
    """
    texts = TypeAdapter(dict[str, str]).validate_python(yaml.safe_load(path.read_text(encoding="utf-8")))
    return {directory: Template(text) for directory, text in texts.items()}


def vocabularies(tasks: Mapping[str, TaskDef]) -> dict[str, LabelSet]:
    """Classification labels are grouped into label sets that are named by the answer.

    Returns:
        Label sets keyed by task directory.

    Raises:
        TimeNetConnectorError: If a classification task has no target name.
    """
    label_sets = {}
    for directory, definition in tasks.items():
        if not definition.options:
            continue
        if definition.target_name is None:
            raise TimeNetConnectorError(f"HEARTS {directory} needs a target name for its label set")
        name = Annotation(key="name", value=definition.target_name)
        label_sets[directory] = LabelSet(definition.options, ordered=True, annotations=(name,))
    return label_sets
