"""Tests conversion, serialization and rendering on a small generated VerbalTS release."""

import json

import numpy as np
import pytest

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.prompts import SignalPart, VerbosePromptRenderer, render
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import Split, read_value
from timenet.writer import TimeFWriter
from timenet_connectors.datasets.seqml.verbalts import VerbalTsConnector
from timenet_connectors.datasets.seqml.verbalts.release import COMPONENTS
from timenet_connectors.datasets.seqml.verbalts.source import partitions


@pytest.fixture
def release(tmp_path):
    for component in COMPONENTS:
        folder = tmp_path / component.name
        folder.mkdir()
        meta = {
            "attr_list": [field.column for field in component.attributes],
            "attr_n_ops": [len(field.labels) for field in component.attributes],
            "final_split": {"train": 3, "valid": 3, "test": 3},
        }
        (folder / "meta.json").write_text(json.dumps(meta))
        for split, offset in (("train", 0), ("valid", 10), ("test", 20)):
            width = max(len(component.channels), 1)
            values = np.arange(3 * component.steps * width, dtype=np.float64).reshape(3, component.steps, width)
            codes = np.zeros((3, len(component.attributes)), dtype=np.int64)
            captions = [
                ["The trend type is linear.The trend direction is up.\nThere is 0 season cycle."] for _ in range(3)
            ]
            if component.name == "synthetic_m":
                values[:, :, 1] = -values[:, :, 0] - 0.059551802733068
                codes[:, 3] = 1
                for caption in captions:
                    caption[0] += "\nFlip the variable 1 along y-axis can get variable 2."
            if component.name == "BlindWays":
                captions = [["A person walks with a cane."] for _ in range(3)]
            if component.name == "Weather":
                values[0] = -1 + offset
                values[1, 9, 11] = -138.92862523853114
                values[2] = 3 + offset
                captions = [[rf"{split} row {i}, 5\u00b0C", "Another forecast.", "Third forecast."] for i in range(3)]
            if component.name in {"ETTm1", "istanbul_traffic"}:
                variable = "HUFL" if component.name == "ETTm1" else "TI"
                caption = (
                    f"This sequence is {variable}.\n"
                    "The main season cycles is around 1 pi.\n"
                    "The distribution of the value in time series is symmetrical, and has low kurtosis.\n"
                    "For the ovearll shape, the time series going up rapidly.\n"
                    "At the beginning: the time series going up rapidly.\n"
                    "At the middle: the time series going up rapidly.\n"
                    "At the end: the time series going up rapidly."
                )
                captions = [[caption] for _ in range(3)]
                codes[:, 3] = 2
                values[0] = 0
                if component.name == "ETTm1":
                    codes[0, 2] = -1
                values[2] = values[1]
            np.save(folder / f"{split}_ts.npy", values)
            np.save(folder / f"{split}_attrs_idx.npy", codes)
            np.save(folder / f"{split}_text_caps.npy", captions)
    return tmp_path


def _target(task):
    assert task.targets and len(task.targets) == 1
    record = task.targets[0]
    assert isinstance(record, Record)
    return record


def test_generation_targets_survive_a_mixed_release(release):
    dataset = VerbalTsConnector().convert(release)
    dataset.derive_schema()
    with TimeFWriter(release / "output", dataset) as writer:
        writer.write()
    with TimeFReader(open_local_version(release / "output/seqml/verbalts/2.0.0")) as reader:
        tasks = reader.read_tasks(split=Split.TEST)
        by_window = {_target(task).metadata["source_record_id"]: task for task in tasks}
        assert len(tasks) == len(by_window) == 13

        # The retained training windows contain -1 and 3. Their mean is 1 and standard deviation is 2.
        for row, expected in ((0, 9), (2, 11)):
            task = by_window[f"verbalts-Weather-test-{row:05d}"]
            prompt = read_value(task.prompt)
            assert prompt and prompt.endswith(f"test row {row}, 5°C")
            assert _target(task).metadata["original_caption"] == rf"test row {row}, 5\u00b0C"
            assert _target(task).signals[0].to_numpy()[0] == expected
        assert "verbalts-Weather-test-00001" not in by_window

        for name, variable in (("ETTm1", "HUFL"), ("istanbul_traffic", "TI")):
            task = by_window[f"verbalts-{name}-test-00001"]
            prompt = read_value(task.prompt)
            assert prompt and "one cycle across the window" in prompt
            assert "Overall, the fitted line rises sharply." in prompt
            original = _target(task).metadata["original_caption"]
            assert "ovearll" in original and "1 pi" in original and original not in prompt
            assert _target(task).signals[0].name == variable
            cycles = [read_value(a.value) for a in _target(task).annotations if a.key == "season_cycles"]
            assert cycles == [1]

        task = by_window["verbalts-synthetic_m-test-00002"]
        prompt = read_value(task.prompt)
        assert prompt and "Variable 1 has an upward linear trend." in prompt
        rendered = render(task, VerbosePromptRenderer())
        assert not any(isinstance(part, SignalPart) for part in rendered.input)
        signals = [part.signal for part in rendered.target if isinstance(part, SignalPart)]
        assert [signal.name for signal in signals] == ["variable 1", "variable 2"]
        assert "shifted down by about 0.06" in prompt
        assert [signal.to_numpy()[0] for signal in signals] == pytest.approx([512, -512.0595518027331])


def test_unknown_frequency_is_rejected_with_its_source_row(release):
    path = release / "synthetic_u" / "train_text_caps.npy"
    captions = np.load(path).astype("U150")
    captions[1, 0] += "\nThere is a high frequency component with a period of 128."
    np.save(path, captions)
    with pytest.raises(TimeNetConnectorError, match=r"verbalts-synthetic_u-train-00001.*128"):
        VerbalTsConnector().convert(release)


@pytest.mark.parametrize("file", ["train_attrs_idx.npy", "train_text_caps.npy"])
def test_numeric_captions_and_float_codes_are_rejected(release, file):
    path = release / "synthetic_u" / file
    np.save(path, np.zeros(np.load(path).shape, dtype=np.float64))
    with pytest.raises(TimeNetConnectorError, match=file):
        next(partitions(release, COMPONENTS[0]))
