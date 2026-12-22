"""Checks that generation prompts reference the matching released windows."""

import json

import numpy as np
import pytest

from timenet.dataset import RegularAxis
from timenet.errors import TimeFFormatError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import Split, read_value
from timenet.writer import TimeFWriter
from timenet_connectors.datasets.seqml.verbalts.connector import VerbalTsConnector
from timenet_connectors.datasets.seqml.verbalts.source import VerbalTsComponent


_ETTM1_META = {"attr_list": ["var_id", "trend", "season", "skewness", "kurtosis"], "attr_n_ops": [7, 2, 9, 3, 3]}


def _write_component(folder, meta, windows, codes, captions):
    folder.mkdir()
    (folder / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
    for split in ("train", "valid", "test"):
        np.save(folder / f"{split}_ts.npy", np.asarray(windows, dtype=np.float64))
        np.save(folder / f"{split}_attrs_idx.npy", np.asarray(codes, dtype=np.int64))
        np.save(folder / f"{split}_text_caps.npy", np.asarray(captions))


def _convert(name, folder):
    return VerbalTsConnector().convert([VerbalTsComponent.from_release(name, folder)])


def test_generation_tasks_keep_each_caption_and_target_window(tmp_path):
    meta = {"attr_list": ["trend_types", "trend_directions", "season_cycles"], "attr_n_ops": [4, 2, 4]}
    windows = np.arange(6, dtype=np.float64).reshape(1, 6, 1)
    _write_component(tmp_path / "synthetic_u", meta, windows, [[2, 0, 3]], [["A rising series."]])

    dataset = _convert("synthetic_u", tmp_path / "synthetic_u")
    first = list(dataset.iter_tasks())
    second = list(dataset.iter_tasks())

    assert len(dataset.records) == len(first) == 3
    assert [read_value(task.prompt) for task in first] == [read_value(task.prompt) for task in second]
    assert [task.split for task in first] == [Split.TRAIN, Split.VALIDATION, Split.TEST]
    assert dataset.get_test()[0].targets == first[2].targets
    assert all(task.inputs == () and task.input_annotations == () for task in first)
    assert {annotation.key: read_value(annotation.value) for annotation in dataset.annotations} == {
        "synthetic_u_trend_type_labels": ["linear", "quadratic", "exponential", "logistic"],
        "synthetic_u_trend_direction_labels": ["up", "down"],
        "synthetic_u_season_cycles_labels": ["0", "1", "2", "4"],
    }
    target = next(
        record
        for record in dataset.records
        if record.metadata["source_record_id"] == "verbalts-synthetic_u-train-00000"
    )
    assert first[0].targets == (target,)
    assert target.signals[0].to_numpy().tolist() == [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
    assert [signal.name for signal in target.signals] == ["variable 1"]
    assert {annotation.key: read_value(annotation.value) for annotation in target.annotations} == {
        "component": "synthetic_u",
        "trend_type": "exponential",
        "trend_direction": "up",
        "season_cycles": 4,
    }


def test_single_channel_windows_are_named_by_their_variable_and_checked_against_the_caption(tmp_path):
    windows = np.zeros((2, 4, 1))
    codes = [[0, 0, -1, 2, 1], [6, 1, 2, 0, 0]]
    captions = [["This sequence is HUFL.\nFlat."], ["This sequence is OT.\nFlat."]]
    _write_component(tmp_path / "ETTm1", _ETTM1_META, windows, codes, captions)

    dataset = _convert("ETTm1", tmp_path / "ETTm1")

    named = {
        record.metadata["source_record_id"]: [signal.name for signal in record.signals] for record in dataset.records
    }
    assert named["verbalts-ETTm1-train-00000"] == ["HUFL"]
    assert named["verbalts-ETTm1-test-00001"] == ["OT"]
    first = next(
        record for record in dataset.records if record.metadata["source_record_id"] == "verbalts-ETTm1-train-00000"
    )
    assert {annotation.key: read_value(annotation.value) for annotation in first.annotations} == {
        "component": "ETTm1",
        "variable": "HUFL",
        "trend": "upward",
        "season_code": -1,
        "skewness": "symmetrical",
        "kurtosis": "normal",
    }
    vocabularies = {annotation.key: read_value(annotation.value) for annotation in dataset.annotations}
    assert vocabularies["ettm1_variable_labels"] == ["HUFL", "HULL", "MUFL", "MULL", "LUFL", "LULL", "OT"]
    assert vocabularies["ettm1_season_code_labels"] == [str(code) for code in range(-1, 9)]

    dataset.derive_schema()
    with TimeFWriter(tmp_path / "built", dataset) as output:
        output.write()
    with TimeFReader(open_local_version(tmp_path / "built/seqml/verbalts/1.0.0")) as reader:
        back = reader.read()
    assert {annotation.key: read_value(annotation.value) for annotation in back.annotations} == vocabularies

    captions[1] = ["This sequence is HULL.\nFlat."]
    _write_component(tmp_path / "ETTm1-wrong", _ETTM1_META, windows, codes, captions)
    with pytest.raises(TimeFFormatError, match="opens with"):
        _convert("ETTm1", tmp_path / "ETTm1-wrong")


def test_codes_without_a_release_value_are_refused(tmp_path):
    _write_component(tmp_path / "ETTm1", _ETTM1_META, np.zeros((1, 4, 1)), [[0, 0, 9, 2, 1]], [["This is HUFL."]])

    with pytest.raises(TimeFFormatError, match="holds code 9 for 'season'"):
        _convert("ETTm1", tmp_path / "ETTm1")


def test_augmented_windows_sit_on_their_split_timeline(tmp_path):
    first = np.arange(32.0)
    # Regular slide, short final slide, repeat, and new variable.
    windows = [first, first + 30, first + 34, first + 34, np.ones(32)]
    codes = [[0, 0, 0, 2, 1]] * 4 + [[6, 0, 0, 2, 1]]
    captions = [["This sequence is HUFL."]] * 4 + [["This sequence is OT."]]
    _write_component(tmp_path / "ETTm1", _ETTM1_META, np.reshape(windows, (5, 32, 1)), codes, captions)

    records = _convert("ETTm1", tmp_path / "ETTm1").records

    train = records[:5]
    assert [axis.start_index for record in train if isinstance(axis := record.signals[0].time_axis, RegularAxis)] == [
        0,
        30,
        34,
        34,
        0,
    ]
    assert all(record.start_time is train[0].start_time for record in train)
    assert train[0].start_time.timestamp is None
    assert records[5].start_time is not train[0].start_time
    assert train[1].signals[0].span_us == (30 * 900_000_000, 62 * 900_000_000)

    windows[2] = np.full(32, 7.0)
    _write_component(tmp_path / "ETTm1-torn", _ETTM1_META, np.reshape(windows, (5, 32, 1)), codes, captions)
    with pytest.raises(TimeFFormatError, match="window 2 does not continue window 1"):
        _convert("ETTm1", tmp_path / "ETTm1-torn")


def test_fixed_channels_keep_their_array_columns(tmp_path):
    meta = {"attr_list": ["guide", "hand"], "attr_n_ops": [2, 3]}
    n_channels = 72
    windows = np.arange(3 * n_channels, dtype=np.float64).reshape(1, 3, n_channels)
    _write_component(tmp_path / "BlindWays", meta, windows, [[1, 2]], [["Walks."]])

    signals = _convert("BlindWays", tmp_path / "BlindWays").records[0].sources[0].signals

    assert [signal.name for signal in signals[:4]] == ["joint00_0", "joint00_1", "joint00_2", "joint01_0"]
    assert [signal.to_numpy()[0] for signal in signals] == list(range(n_channels))

    _write_component(tmp_path / "BlindWays-narrow", meta, np.zeros((1, 3, 71)), [[1, 2]], [["Walks."]])
    with pytest.raises(TimeFFormatError, match="holds 71 channels per window, but the release names 72"):
        _convert("BlindWays", tmp_path / "BlindWays-narrow")


def test_meta_that_disagrees_with_the_codebook_is_refused(tmp_path):
    folder = tmp_path / "BlindWays"
    folder.mkdir()
    (folder / "meta.json").write_text(
        json.dumps({"attr_list": ["guide", "hand"], "attr_n_ops": [2, 4]}), encoding="utf-8"
    )
    with pytest.raises(TimeFFormatError, match=r"states the option counts \[\('guide', 2\), \('hand', 4\)\]"):
        _convert("BlindWays", folder)
