from pathlib import Path

import pytest

from timenet import TimeNet
from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, SignalPart, TextPart, render
from timenet.registry import LocalRegistry
from timenet.types import Annotation, AnswerTask, Split, TimeSeriesSpec, read_value
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.leochen085.slip import SlipConnector
from timenet_connectors.datasets.leochen085.slip_captions import connector
from timenet_connectors.datasets.leochen085.slip_captions.captions import signal_caption


def test_only_the_cleaned_answer_is_used_for_training(tmp_path: Path, monkeypatch):
    exclusions = tmp_path / "constant_windows.json"
    exclusions.write_text('{"1":"train-00000-of-00001:0"}', encoding="utf-8")
    monkeypatch.setattr(connector, "_CONSTANT_WINDOWS", exclusions)
    parent = TimeFDataset(metadata=SlipConnector().metadata())
    spec = TimeSeriesSpec(spec_type="slip_series", name="SLIP sensor series", unit_value=None)

    def signal(name: str, values: list[float]) -> Signal:
        return Signal.from_values(values, name=name, spec=spec, time_axis=OrdinalAxis())

    parent.add_record(
        Record(
            metadata={"source_record_id": "train-00000-of-00001:0"},
            sources=[Source("Web Traffic", signals=[signal("Web Traffic", [0, 0, 0])])],
        )
    )
    original = (
        "Wrist measurements at 30 Hz.For Y-axis acceleration, the readings also has a trend of decrease "
        "from 0 to 2. For X-axis acceleration, The statistics summary of the time series: mean is -0.50, "
        "std is 0.41, min is -1.00 at position 0, max is 0.00 at position 2. "
        "The series shows a long cycle with a period of about 360 steps. The subject is walking."
    )
    parent.add_record(
        Record(
            metadata={"source_record_id": "train-00000-of-00001:1"},
            sources=[
                Source(
                    "Capture24",
                    signals=[
                        signal("Y-axis acceleration", [3, 2, 1]),
                        signal("X-axis acceleration", [-1, -0.5, 0]),
                        signal("Z-axis acceleration", [1, 2, 1]),
                    ],
                )
            ],
            annotations=[Annotation("caption0", value=original), Annotation("caption1", value="A paraphrase.")],
        )
    )
    store_dataset(parent, tmp_path)
    child = connector.SlipCaptionsConnector()
    with open_parents(child.metadata(), LocalRegistry(tmp_path)) as context:
        store_dataset(child.compose(None, context), tmp_path)

    with TimeNet(sources=[tmp_path]).open("leochen085/slip-captions@1.0.0") as reader:
        (task,) = reader.read_tasks()
        assert isinstance(task, AnswerTask) and task.split == Split.TRAIN
        inherited = reader.get(Record, 2, parent=ParentAlias("corpus"))
        assert reader.record_ids() == (inherited.id,) == (task.inputs[0].id,)
        assert task.targets and read_value(task.targets[0]) == (
            "For Y-axis acceleration, the signal trends downward from sample 0 to sample 2.\n"
            "For X-axis acceleration, the mean is -0.50 and the standard deviation is 0.41. "
            "The minimum is -1.00 at sample 0 and the maximum is 0.00 at sample 2. "
            "A repeating pattern was detected."
        )
        shown = render(task, BasicPromptRenderer())
        assert [p.signal.to_numpy().tolist() for p in shown.input if isinstance(p, SignalPart)] == [
            [-1, -0.5, 0],
            [3, 2, 1],
            [1, 2, 1],
        ]
        (question,) = [p.text for p in shown.input if isinstance(p, TextPart)]
        assert "X-axis acceleration, Y-axis acceleration, Z-axis acceleration" in question
        assert not task.input_annotations and original not in question and "paraphrase" not in question


def test_unknown_feature_cannot_be_silently_dropped():
    text = "Sensor data.The readings has low noise, the readings also has a trend of increase from 0 to nan."
    with pytest.raises(TimeNetConnectorError, match="train-00000-of-00001:1: unknown SLIP feature"):
        signal_caption(text, "train-00000-of-00001:1")
