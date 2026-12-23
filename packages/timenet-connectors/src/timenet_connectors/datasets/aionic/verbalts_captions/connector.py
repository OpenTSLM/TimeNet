"""VerbalTS generation targets are reused as inputs for captioning."""

from dataclasses import dataclass
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, EntityId, Split, Task, TSGenerationTask, read_value
from timenet.types.reference_keys import ParentAlias


_SYNTHETIC = "Describe the trend, seasonal cycles, high-frequency components and local features of variable 1."
_MEASURED = (
    " Describe the distribution and overall trend. Which frequency from 1 to 9 cycles per window is strongest? "
    "Describe the trend and any peaks in each third. Count a peak only if it exceeds the 10 samples "
    "on each side within that third."
)
_PROMPTS = {
    "synthetic_u": _SYNTHETIC,
    "synthetic_m": f"{_SYNTHETIC} Explain how variable 2 relates to variable 1.",
    "ETTm1": "The electricity series {channel} is sampled every 15 minutes." + _MEASURED,
    "istanbul_traffic": "The Istanbul traffic index {channel} is sampled every 10 minutes." + _MEASURED,
}
_EXCLUDED = {"Weather", "BlindWays"}
_COMPONENTS = _PROMPTS.keys() | _EXCLUDED


@dataclass(frozen=True)
class _Caption:
    prompt: str
    text: str
    split: Split


def _window(task: Task) -> Record:
    if not isinstance(task, TSGenerationTask) or not task.targets or len(task.targets) != 1:
        raise TimeNetConnectorError(f"Expected a single VerbalTS generation target at task {task.id}")
    record = task.targets[0]
    if not isinstance(record, Record) or not record.signals:
        raise TimeNetConnectorError(f"Missing VerbalTS signal window at task {task.id}")
    return record


def _component(record: Record) -> str:
    names = [read_value(a.value) for a in record.annotations if a.key == "component"]
    if len(names) != 1 or not isinstance(names[0], str) or names[0] not in _COMPONENTS:
        raise TimeNetConnectorError(f"Unexpected VerbalTS component on record {record.id}: {names}")
    return names[0]


def _caption(task: Task, record: Record, component: str) -> _Caption:
    # In the pinned parent, only the first paragraph is added by the generation connector.
    text = read_value(task.prompt)
    if not text or task.split is None:
        raise TimeNetConnectorError(f"Missing VerbalTS prompt or split at task {task.id}")
    instruction, _, caption = text.partition("\n\n")
    if not instruction.startswith("Generate ") or f"for {component}." not in instruction or not caption.strip():
        raise TimeNetConnectorError(f"Invalid VerbalTS generation prompt at task {task.id}")
    original = record.metadata.get("original_caption")
    if not isinstance(original, str) or not original.strip() or caption == original:
        raise TimeNetConnectorError(f"Expected a corrected caption and its source text at VerbalTS task {task.id}")
    prompt = _PROMPTS[component].format(channel=record.signals[0].name)
    return _Caption(prompt, caption, task.split)


class VerbalTsCaptionsConnector(BaseConnector[None]):
    """One caption is requested per eligible window in the parent's original split."""

    def download(self, cache_dir: Path) -> None:
        """All signals and captions are provided by the pinned generation release."""

    # ruff: ignore[unused-method-argument] (all inputs are supplied by the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Only windows with captions based on signal features are imported.

        Returns:
            Answer tasks with inherited signals and the corrected caption text.

        Raises:
            TimeNetConnectorError: If generation windows are missing or repeated.
        """
        parent = context.parents[ParentAlias("generation")]
        captions: dict[EntityId, _Caption] = {}
        for task in parent.iter_tasks():
            record = _window(task)
            component = _component(record)
            if component in _EXCLUDED:
                continue
            if record.id in captions:
                raise TimeNetConnectorError(f"Repeated VerbalTS generation target for record {record.id}")
            captions[record.id] = _caption(task, record, component)
        if not captions:
            raise TimeNetConnectorError("No VerbalTS windows with signal-based captions")

        dataset = TimeFDataset(metadata=self.metadata())
        imported = dataset.import_from(parent, records=captions)
        dataset.set_task_stream(
            [AnswerTask],
            lambda: (
                AnswerTask(inputs=(imported.records[key],), prompt=item.prompt, targets=item.text, split=item.split)
                for key, item in captions.items()
            ),
        )
        return dataset


CONNECTOR = VerbalTsCaptionsConnector
