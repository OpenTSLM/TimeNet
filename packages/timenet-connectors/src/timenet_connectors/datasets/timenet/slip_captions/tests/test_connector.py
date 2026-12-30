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
from timenet_connectors.datasets.timenet.slip_captions import connector
from timenet_connectors.datasets.timenet.slip_captions.captions import read_reliable_claims_by_channel


SPEC = TimeSeriesSpec(spec_type="slip_series", name="SLIP sensor series", unit_value=None)
LEFT = "Left Hemisphere Electroencephalography"
OCCIPITAL = "Occipital Electroencephalography"
PARIETAL = "Parietal Region Electroencephalography"


def _window(row: int, source: str, caption: str, signals: dict[str, list[float]]) -> Record:
    return Record(
        metadata={"source_record_id": f"train-00000-of-00001:{row}"},
        sources=[
            Source(
                source,
                signals=[
                    Signal.from_values(values, name=name, spec=SPEC, time_axis=OrdinalAxis())
                    for name, values in signals.items()
                ],
            )
        ],
        annotations=[
            Annotation("domain", value="IoT"),
            Annotation("caption0", value=caption),
            Annotation("caption1", value="A paraphrase."),
        ],
    )


def test_the_question_names_each_feature_of_the_answer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(connector, "_EXPECTED_TASKS", 1)
    monkeypatch.setattr(connector, "_EXPECTED_EXCLUSIONS", 1)
    parent = TimeFDataset(metadata=SlipConnector().metadata())
    parent.add_record(
        _window(
            0,
            "Web Traffic",
            "Daily counts.The readings has high noise, the readings has no trend. "
            "The series shows a long cycle with a period of about 360 steps.",
            {"Web Traffic": [0, 1, 0]},
        )
    )
    parent.add_record(
        _window(
            1,
            "auditory",
            f"Brain signals at 65 Hz.For {PARIETAL}, the readings also has a trend of decrease from 0 to 2, "
            f"the readings has high noise. For {LEFT}, The statistics summary of the time series: mean is -0.00, "
            "std is 0.41, min is -0.50 at position 0, max is 0.50 at position 2. "
            "The series shows a long cycle with a period of about 360 steps. The subject is listening.",
            {PARIETAL: [3, 2, 1], LEFT: [-0.5, 0, 0.5], OCCIPITAL: [1, 2, 1]},
        )
    )
    store_dataset(parent, tmp_path)
    child = connector.SlipCaptionsConnector()
    with open_parents(child.metadata(), LocalRegistry(tmp_path)) as context:
        store_dataset(child.compose(None, context), tmp_path)

    with TimeNet(sources=[tmp_path]).open("timenet/slip-captions@1.0.0") as reader:
        (task,) = reader.read_tasks()
        assert isinstance(task, AnswerTask) and task.split == Split.TRAIN
        inherited = reader.get(Record, 2, parent=ParentAlias("corpus"))
        assert reader.record_ids() == (inherited.id,) == (task.inputs[0].id,)
        assert [annotation.key for annotation in inherited.annotations] == ["domain"]
        shown = render(task, BasicPromptRenderer())
        assert [part.signal.to_numpy().tolist() for part in shown.input if isinstance(part, SignalPart)] == [
            [-0.5, 0, 0.5],
            [1, 2, 1],
            [3, 2, 1],
        ]
        assert [part.text for part in shown.input if isinstance(part, TextPart)] == [
            f"The channels in order are {LEFT}, {OCCIPITAL}, {PARIETAL}. "
            "Answer the questions about each channel below. Sample positions start at zero.\n"
            f"{PARIETAL}: Is the linear trend from sample 0 to sample 2 upward or downward?\n"
            f"{LEFT}: Estimate the mean, population standard deviation, minimum and maximum. "
            "Report each to two decimal places. Give one sample position for the minimum and one for the maximum."
        ]
        assert [read_value(target) for target in task.targets or ()] == [
            f"{PARIETAL}: The linear trend from sample 0 to sample 2 is downward.\n"
            f"{LEFT}: The mean is 0.00 and the standard deviation is 0.41. "
            "The minimum is -0.50 at sample 0 and the maximum is 0.50 at sample 2."
        ]


@pytest.mark.parametrize(
    ("caption", "message"),
    [
        ("Sensor data.The readings also has a trend of increase from 0 to 3.", "1: invalid trend interval"),
        ("Sensor data.The readings also has a trend of increase from 0 to nan.", "1: unknown feature"),
        ("Sensor data.For Frontal EEG, the readings has low noise.", "1: caption0 describes the unknown channel"),
    ],
)
def test_text_that_is_not_understood_is_not_silently_dropped(caption: str, message: str):
    record = _window(1, "Web Traffic", caption, {"Web Traffic": [1, 2, 3]})
    with pytest.raises(TimeNetConnectorError, match=message):
        read_reliable_claims_by_channel(caption, {s.name: s for s in record.signals}, "train-00000-of-00001:1")


def test_only_supported_trends_survive_in_a_mixed_caption():
    # The spike reverses the fitted slope of the first interval. The second just alternates.
    values: list[float] = [*range(15, 0, -1), 1000, *([0, 1] * 8), 3, 2, 1]
    caption = (
        "Daily counts. The readings also has a trend of increase from 0 to 15, "
        "the readings also has a trend of increase from 16 to 31, "
        "the readings also has a trend of decrease from 32 to 34."
    )
    record = _window(1, "Web Traffic", caption, {"Web Traffic": values})
    claims = read_reliable_claims_by_channel(caption, {s.name: s for s in record.signals}, "train-00000-of-00001:1")
    assert [claim.answer() for claim in claims["Web Traffic"]] == [
        "The linear trend from sample 32 to sample 34 is downward."
    ]
