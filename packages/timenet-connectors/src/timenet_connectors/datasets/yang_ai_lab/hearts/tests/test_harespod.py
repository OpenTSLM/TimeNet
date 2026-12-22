import json
import pickle

import numpy as np
import pandas as pd
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, TextPart, render
from timenet.reader import TimeFReader
from timenet.types import TimeSeriesSpec, read_values
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsPromptRenderer
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.corpus import (
    SELECTED_BY_TIMESTAMP,
    SELECTED_BY_VALUES,
    HarespodCorpus,
    positions_of_matching_window,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.records import case_records
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.harespod.tasks import convert_case
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import (
    corpus_composed_from_registry,
    store_original_release,
)


def signal(values, name="rsp", rate=100):
    return Signal(
        name=name,
        data=np.asarray(values, dtype=np.float64),
        time_axis=RegularAxis.from_rate_hz(rate),
        spec=TimeSeriesSpec(spec_type=name, name=name, dtype="float64", unit_value=None),
    )


def _original_recording(*signals):
    return Record(
        sources=(Source(name="Continuous recording", signals=signals),),
        metadata={"source_record_id": "harespod-219a", "recording_start_local": "2023-02-19T08:56:34"},
    )


def _write_case(cases, directory, payload):
    folder = cases / directory
    folder.mkdir(parents=True)
    (folder / "0.pkl").write_bytes(pickle.dumps(payload))


def _benchmark_reply(task):
    rendered = render(task, HeartsPromptRenderer(signal_renderer=BasicPromptRenderer()))
    (reply,) = rendered.target
    assert isinstance(reply, TextPart)
    return json.loads(reply.text)


def test_timestamp_windows_roundtrip(tmp_path):
    directory = "harespod/altitude_ranking_respiration"
    corpus = HarespodCorpus({directory: TASKS[directory]})
    registry = tmp_path / "registry"
    store_original_release(registry, corpus, [_original_recording(signal(np.arange(15) / 15))])
    frame = pd.DataFrame(
        {"timestamp": pd.date_range("2023-02-19 08:56:34", periods=15, freq="10ms"), "rsp": np.arange(15) / 15}
    )
    payload = {
        "subject_id": "219a",
        "segment_dfs": {"A": frame.iloc[:5], "B": frame.iloc[5:10], "C": frame.iloc[10:]},
        "GT": ["C", "A", "B"],
    }
    _write_case(tmp_path / "cases", directory, payload)
    with corpus_composed_from_registry(corpus, registry, tmp_path / "cases") as child:
        assert read_values(child.tasks[0].targets) == ("C, A, B",)
        assert _benchmark_reply(child.tasks[0]) == {"ranking": ["C", "A", "B"]}
        window_b = child.tasks[0].inputs[1].signals[0]
        np.testing.assert_allclose(window_b.to_numpy(), np.arange(5, 10) / 15)
        assert window_b.metadata["selection"] == SELECTED_BY_TIMESTAMP
        assert window_b.metadata["parent_start_us"] == 50_000
        path = store_dataset(child, registry)
    with TimeFReader.open(path) as reader:
        assert len(tuple(reader.iter_tasks())) == 1


def test_reset_clock_windows_record_where_they_start_in_the_original_recording(tmp_path):
    directory = "harespod/hr_resp_pairing"
    corpus = HarespodCorpus({directory: TASKS[directory]})
    respiration = np.array([0.1, 0.3, 0.4, 0.2, 0.8, 0.5, 0.9, 0.7])
    heart = np.array([0.6, 0.61, 0.65, 0.7, 0.72, 0.8, 0.85, 0.9])
    registry = tmp_path / "registry"
    original = _original_recording(signal(respiration, rate=1), signal(heart, name="hr", rate=1))
    store_original_release(registry, corpus, [original])
    clock = pd.to_timedelta([0, 1], unit="s")
    payload = {
        "subject_id": "219a",
        "respiration_dfs": {
            "respiration_A": pd.DataFrame({"timestamp": clock, "rsp": respiration[2:4]}),
            "respiration_B": pd.DataFrame({"timestamp": clock, "rsp": respiration[6:8]}),
        },
        "hr_dfs": {
            "hr_1": pd.DataFrame({"timestamp": clock, "hr": heart[6:8]}),
            "hr_2": pd.DataFrame({"timestamp": clock, "hr": heart[2:4]}),
        },
        "GT": {"A": "2", "B": "1"},
    }
    _write_case(tmp_path / "cases", directory, payload)
    with corpus_composed_from_registry(corpus, registry, tmp_path / "cases") as child:
        (task,) = child.tasks
        matches = [target for target in task.targets or () if isinstance(target, Record)]
        starts = [record.signals[0].metadata["parent_start_us"] for record in (*task.inputs, *matches)]
        assert starts == [2_000_000, 6_000_000, 2_000_000, 6_000_000]
        assert task.inputs[0].signals[0].metadata["selection"] == SELECTED_BY_VALUES
        np.testing.assert_array_equal(matches[0].signals[0].to_numpy(), heart[2:4])


def test_reset_clock_requires_unique_matching_window():
    positions = positions_of_matching_window(signal([0.3, 0.4, 0.2]), signal([0.1, 0.3, 0.4, 0.2, 0.8]))
    assert positions.tolist() == [1, 2, 3]


def test_ambiguous_matching_window_is_rejected():
    with pytest.raises(TimeNetConnectorError, match="found 3"):
        positions_of_matching_window(signal([0, 0]), signal([0, 0, 0, 0]))


def test_reset_window_checks_sample_clock():
    with pytest.raises(TimeNetConnectorError, match="different sample clock"):
        positions_of_matching_window(signal([0.3, 0.4], rate=1), signal([0.1, 0.3, 0.4]))


def test_pairing_follows_question_labels_even_when_source_order_differs(tmp_path):
    directory = "harespod/hr_resp_pairing"
    clock = pd.to_timedelta([0, 1], unit="s")
    respiration = pd.DataFrame({"timestamp": clock, "rsp": [0.1, 0.3]})
    heart = pd.DataFrame({"timestamp": clock, "hr": [0.2, 0.4]})
    payload = {
        "subject_id": "219a",
        "respiration_dfs": {"respiration_B": respiration, "respiration_A": respiration},
        "hr_dfs": {"hr_2": heart, "hr_1": heart},
        "GT": {"B": "1", "A": "2"},
    }
    case = Case(directory, TASKS[directory], 0, tmp_path / "0.pkl", payload)
    records = case_records(case)
    task = convert_case(case, records)
    assert task.inputs[0] is records.inputs["A"].record
    assert task.targets == (records.candidates["2"].record, records.candidates["1"].record)
    payload["GT"] = {"A": "1", "B": "2", "C": "3"}
    with pytest.raises(TimeNetConnectorError, match="exactly once"):
        convert_case(case, records)
