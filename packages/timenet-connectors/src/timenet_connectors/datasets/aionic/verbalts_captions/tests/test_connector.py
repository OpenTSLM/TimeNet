from pathlib import Path

import pytest

from timenet import TimeNet
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import OrdinalAxis
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, SignalPart, TextPart, render
from timenet.registry import LocalRegistry
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec, TSGenerationTask, read_value
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.aionic.verbalts_captions import VerbalTsCaptionsConnector
from timenet_connectors.datasets.aionic_fixed.verbalts import VerbalTsConnector


_ORIGINAL = "The trend is linear and down.\nThere is a single peak at beginning."
_CAPTION = "Variable 1 has a downward linear trend.\nAt the beginning, there is a single peak."
_INSTRUCTION = "Generate 128 samples per channel at successive steps for synthetic_u."


def _parent(root: Path, prompt: str) -> None:
    parent = TimeFDataset(metadata=VerbalTsConnector().metadata())
    spec = TimeSeriesSpec(spec_type="synthetic", name="Variable", unit_value=None)
    for component in ("Weather", "BlindWays", "synthetic_u"):
        signal = Signal.from_values([0.0, 1.0, -1.0], name="variable 1", time_axis=OrdinalAxis(), spec=spec)
        record = parent.add_record(
            Record(
                metadata={"original_caption": _ORIGINAL},
                sources=[Source(component, signals=[signal])],
                annotations=[Annotation("component", value=component), Annotation("trend_direction", value="down")],
            )
        )
        text = prompt if component == "synthetic_u" else f"Generate samples for {component}.\n\nUnseen context."
        parent.add_task(TSGenerationTask(prompt=text, targets=(record,), split=Split.VALIDATION))
    store_dataset(parent, root)


def test_only_signal_based_captions_are_inherited(tmp_path: Path):
    _parent(tmp_path, f"{_INSTRUCTION}\n\n{_CAPTION}")
    connector = VerbalTsCaptionsConnector()
    with open_parents(connector.metadata(), LocalRegistry(tmp_path)) as context:
        store_dataset(connector.compose(None, context), tmp_path)

    with TimeNet(sources=[tmp_path]).open("aionic/verbalts-captions@1.0.0") as reader:
        (task,) = reader.read_tasks()
        assert isinstance(task, AnswerTask) and task.split == Split.VALIDATION
        inherited = reader.get(Record, 3, parent=ParentAlias("generation"))
        assert reader.record_ids() == (inherited.id,) == (task.inputs[0].id,)
        assert task.targets and read_value(task.targets[0]) == _CAPTION
        assert task.inputs[0].metadata["original_caption"] == _ORIGINAL
        shown = render(task, BasicPromptRenderer())
        assert [p.signal.to_numpy().tolist() for p in shown.input if isinstance(p, SignalPart)] == [[0, 1, -1]]
        (question,) = [p.text for p in shown.input if isinstance(p, TextPart)]
        assert question.startswith("Describe") and _CAPTION not in question and _INSTRUCTION not in question
        assert _ORIGINAL not in question
        assert not task.input_annotations


def test_generation_instruction_alone_cannot_become_a_caption(tmp_path: Path):
    _parent(tmp_path, _INSTRUCTION)
    connector = VerbalTsCaptionsConnector()
    with (
        open_parents(connector.metadata(), LocalRegistry(tmp_path)) as context,
        pytest.raises(TimeNetConnectorError, match="Invalid VerbalTS generation prompt"),
    ):
        connector.compose(None, context)
