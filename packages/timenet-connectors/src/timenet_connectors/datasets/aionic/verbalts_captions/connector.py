"""Turns the VerbalTS generation targets into inputs of captioning tasks."""

from dataclasses import dataclass
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, EntityId, Split, Task, TSGenerationTask, read_value
from timenet.types.reference_keys import ParentAlias


_SYNTHETIC = "Describe the trend, seasonal cycles, high-frequency components and local features of variable 1."
# These definitions reproduce every trend, skewness, kurtosis and peak label in the electricity and traffic captions.
_MEASURED = (
    " Describe the distribution and overall trend. Which frequency from 1 to 9 cycles per window is strongest? "
    "Describe the trend and any peaks in each third.\n\n"
    "Use these definitions:\n"
    "- Trend: fit a straight line to the window or third. Multiply its slope per sample by the number of samples. "
    "Within ±0.1, there is no clear trend. Within ±0.2, the series rises or falls slowly. "
    "Within ±0.3, it rises or falls. Beyond ±0.3, it rises or falls sharply.\n"
    "- Skewness: within ±0.5, the distribution is roughly symmetric. "
    "Otherwise, it is positively or negatively skewed.\n"
    "- Kurtosis: excess kurtosis is low below -0.5, normal within ±0.5 and high above 0.5.\n"
    "- Peak: count a peak only if it exceeds the 10 samples on each side within that third."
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
    """Builds one captioning task for each window whose caption describes only the signals."""

    def download(self, cache_dir: Path) -> None:
        """Downloads nothing, because the parent release holds all signals and captions."""

    # ruff: ignore[unused-method-argument] (all inputs are supplied by the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Imports the eligible windows from the parent and adds one task for each.

        Returns:
            Answer tasks with the signals and the corrected captions of the parent.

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
        for key, item in captions.items():
            record = imported.records[key]
            dataset.add_task(AnswerTask(inputs=(record,), prompt=item.prompt, targets=item.text, split=item.split))
        return dataset


CONNECTOR = VerbalTsCaptionsConnector
