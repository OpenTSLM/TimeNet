import itertools
import json
from pathlib import Path
import pickle

import numpy as np
import pandas as pd
import pytest
import yaml

from timenet.dataset import Record, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeFValidationError, TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, TextPart, render
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry
from timenet.testing import make_dataset
from timenet.types import TimeInterval, TimePoint, read_value, read_values
from timenet.types.references import DatasetRef
from timenet_connectors.datasets.yang_ai_lab import hearts
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsConnector, HeartsPromptRenderer
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.connector import CORPORA
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import OriginalDataset
from timenet_connectors.datasets.yang_ai_lab.hearts.pickles import load_payload


_ORIGINAL = OriginalDataset(
    DatasetRef.parse("example/original@1.0.0"),
    {
        "cgmacros-one": {},
        "cgmacros-two": {},
        "coswara-one": {},
        "coswara-one-cough-heavy": {},
        "coughvid-one": {},
        "harespod-one": {},
        "vctk-p225_001_mic1": {"speaker": {"id": "p225", "accent": "English"}},
        "vctk-p225_001_mic2": {"speaker": {"id": "p225", "accent": "English"}},
    },
)
_CONVERTERS = {folder: converter for corpus in CORPORA for folder, converter in corpus.converters.items()}


@pytest.fixture
def convert(tmp_path):
    """Convert one case through a case file, as a build does."""

    call_numbers = itertools.count()

    def convert_payload(folder, payload, *, index=0):
        # The payload reader caches by path, so each call writes to a new directory.
        directory = tmp_path / str(next(call_numbers))
        directory.mkdir()
        (directory / f"{index}.pkl").write_bytes(pickle.dumps(payload))
        (case,) = Case.read_folder(folder, directory)
        return _CONVERTERS[folder](case, _ORIGINAL)

    return convert_payload


def _benchmark_reply(task):
    dataset = TimeFDataset(metadata=HeartsConnector().metadata())
    for record in task.named_records():
        dataset.add_record(record)
    rendered = render(dataset.add_task(task), HeartsPromptRenderer(signal_renderer=BasicPromptRenderer()))
    (reply,) = rendered.target
    assert isinstance(reply, TextPart)
    return json.loads(reply.text)


def _minutes(count, start="2024-01-25"):
    return [str(time) for time in pd.date_range(start, periods=count, freq="min")]


def _imputation_case():
    times = _minutes(120)
    window = pd.DataFrame({"Timestamp": times, "Libre GL": np.arange(120.0) + 100, "timestamp_min": range(120)})
    window.loc[40:69, "Libre GL"] = 0
    return {
        "subject_id": "one",
        "window_df": window,
        "mask_indices": pd.Index(range(40, 70)),
        "mask_start": times[40],
        "mask_end": times[69],
        "GT": [float(value) for value in range(140, 170)],
    }


def test_imputation_keeps_the_hidden_readings_out_of_the_input(convert):
    task = convert("cgmacros/non_meal_imputation_cgm_only", _imputation_case())
    (window,), (answer,) = task.inputs, task.targets
    assert [signal.name for signal in window.signals] == ["Libre GL"]
    assert window.signals[0].to_numpy()[40:70].tolist() == [0.0] * 30
    assert answer.signals[0].to_numpy().tolist() == [float(value) for value in range(140, 170)]
    assert answer.signals[0].time_axis.time_offset_us(0) == 40 * 60_000_000
    assert task.input_annotations[0].span == TimeInterval.micros(40 * 60_000_000, 70 * 60_000_000)
    assert window.metadata["parent_record"] == "cgmacros-one"
    assert _benchmark_reply(task) == [float(value) for value in range(140, 170)]


def test_a_mask_that_does_not_reach_its_stated_end_is_rejected(convert):
    payload = _imputation_case()
    payload["mask_indices"] = pd.Index(range(39, 69))
    with pytest.raises(TimeNetConnectorError, match="masked rows must run from"):
        convert("cgmacros/non_meal_imputation_cgm_only", payload)


def test_forecast_starts_at_the_meal_on_the_time_axis_of_the_reference_days(convert):
    meal = {"Meal Type": "Lunch", "Calories": 500.0, "Carbs": 60.0, "Protein": 20.0, "Fat": 10.0, "Fiber": 5.0}
    task = convert(
        "cgmacros/meal_forecasting_meal_info",
        {
            "subject_id": "one",
            "reference_cgm_df": pd.DataFrame({"Timestamp": _minutes(10), "Libre GL": np.full(10, 90.0)}),
            "reference_meal_info_df": pd.DataFrame([{"Timestamp": "2024-01-25 00:05:00", **meal}]),
            "window_df": pd.DataFrame({"Timestamp": _minutes(60, "2024-01-28 11:00"), "Libre GL": np.full(60, 95.0)}),
            "meal_info": {"Timestamp": "2024-01-28 12:00:00", **meal},
            "meal_time": pd.Timestamp("2024-01-28 12:00:00"),
            "GT": [100.0] * 30,
        },
    )
    meal_us = (3 * 24 + 12) * 60 * 60_000_000
    assert task.targets[0].signals[0].time_axis.time_offset_us(0) == meal_us
    assert task.inputs[0].time_span == TimeInterval.micros(0, meal_us + 30 * 60_000_000)
    first_meal = next(annotation for annotation in task.input_annotations if annotation.key == "calories")
    assert first_meal.span == TimePoint.micros(5 * 60_000_000)
    assert "The information for this meal is: Timestamp: 2024-01-28 12:00:00, Meal Type: Lunch" in read_value(
        task.prompt
    )


def test_window_comparison_names_the_normal_subject(convert):
    window = pd.DataFrame({"Timestamp": _minutes(3), "Libre GL": [90.0, 95.0, 92.0]})
    payload = {"A": window, "B": window, "A_subject": "one", "B_subject": "two"}
    task = convert("cgmacros/meal_react_comparison", {**payload, "GT": {"A": "Diabetes", "B": "Normal"}})
    assert [record.metadata["parent_record"] for record in task.inputs] == ["cgmacros-one", "cgmacros-two"]
    assert _benchmark_reply(task) == {"normal_subject": "B"}


def test_symptoms_have_full_names_with_and_without_a_recording(convert):
    survey = {"subject_id": "one", "symptoms": {"cough": True, "mp": False}, "GT": "healthy"}
    samples = np.array([0.25, -0.5, 0.125], dtype=np.float32)
    recording = {"audio_type": "cough-heavy", "data": {"signal": samples, "sr": 48000, "quality": 2}}
    with_audio = convert("coswara/cough_covid_status_classification_with_symptoms", {**survey, **recording})
    survey_only = convert("coswara/cough_covid_status_classification_symptoms_only", survey)

    assert [annotation.key for annotation in with_audio.input_annotations] == ["cough", "muscle_pain"]
    assert [annotation.key for annotation in survey_only.annotations] == ["cough", "muscle_pain"]
    assert "Symptoms: Cough: yes, Muscle pain: no" in read_value(survey_only.prompt)
    assert with_audio.inputs[0].signals[0].to_numpy().tolist() == samples.tolist()
    assert with_audio.inputs[0].metadata["parent_record"] == "coswara-one-cough-heavy"
    assert survey_only.inputs == ()
    assert survey_only.metadata["parent_participant"] == "coswara-one"


def test_cough_answers_become_json_booleans_and_one_list_for_each_mfcc_statistic(convert):
    recording = {"subject_id": "one", "sr": 48000, "audio": np.zeros(4, dtype=np.float32)}
    features = {"mfcc_mean": [float(value) for value in range(13)], "mfcc_std": [0.5] * 13}
    assert _benchmark_reply(convert("coughvid/cough_detection_good_qual", {**recording, "GT": False})) == {
        "has_cough": False
    }
    assert _benchmark_reply(convert("coughvid/mfcc_mean_std", {**recording, "GT": features})) == features


def test_altitude_ranking_keeps_the_segments_apart(convert):
    times = pd.date_range("2023-02-19 08:56:34", periods=2, freq="10ms")
    segments = {
        name: pd.DataFrame({"timestamp": times, "rsp": [value, value]})
        for name, value in (("B", 2), ("C", 3), ("A", 1))
    }
    task = convert(
        "harespod/altitude_ranking_respiration",
        {"subject_id": "one", "segment_dfs": segments, "GT": ["C", "A", "B"]},
    )
    assert [record.signals[0].to_numpy()[0] for record in task.inputs] == [1, 2, 3]
    assert [read_value(annotation.value) for annotation in task.input_annotations] == ["A", "B", "C"]
    assert _benchmark_reply(task) == {"ranking": ["C", "A", "B"]}


def test_pairing_follows_the_segment_names_and_not_the_order_in_the_case(convert):
    clock = pd.to_timedelta([0, 1], unit="s")
    payload = {
        "subject_id": "one",
        "respiration_dfs": {
            f"respiration_{name}": pd.DataFrame({"timestamp": clock, "rsp": [0.1, 0.3]}) for name in ("B", "A")
        },
        "hr_dfs": {f"hr_{name}": pd.DataFrame({"timestamp": clock, "hr": [0.2, int(name)]}) for name in ("2", "1")},
        "GT": {"B": "1", "A": "2"},
    }
    task = convert("harespod/hr_resp_pairing", payload)
    assert [record.signals[0].to_numpy()[1] for record in task.targets] == [2, 1]
    assert _benchmark_reply(task) == {"pairing": {"A": "2", "B": "1"}}
    payload["GT"] = {"A": "1", "B": "1"}
    with pytest.raises(TimeNetConnectorError, match="must pair"):
        convert("harespod/hr_resp_pairing", payload)


def test_speech_names_the_accent_and_the_microphone_of_the_original_recording(convert):
    payload = {
        "speaker_id": "p225",
        "recording_id": "p225_p225_001",
        "waveform": np.zeros(4, dtype=np.float32),
        "GT": 1,
    }
    folder = "vctk/waveform_temporal_direction_detection"
    task = convert(folder, payload, index=1)
    assert read_values(task.targets) == ("reversed",)
    assert "Speaker: p225 (accent: English)." in read_value(task.prompt)
    assert task.inputs[0].metadata["parent_record"] == "vctk-p225_001_mic2"


def test_a_case_of_an_unknown_original_recording_is_rejected(convert):
    payload = {"subject_id": "unknown", "sr": 48000, "audio": np.zeros(4, dtype=np.float32), "GT": True}
    with pytest.raises(TimeNetConnectorError, match=r"example/original@1\.0\.0 has no record 'coughvid-unknown'"):
        convert("coughvid/cough_detection_good_qual", payload)


def test_a_pickle_with_an_unexpected_class_is_not_loaded(tmp_path):
    path = tmp_path / "0.pkl"
    path.write_bytes(pickle.dumps({"file": path}))
    with pytest.raises(TimeNetConnectorError, match="pathlib"):
        load_payload(str(path))


def test_each_task_folder_has_a_question_and_each_corpus_a_parent():
    questions = yaml.safe_load(Path(hearts.__file__).with_name("questions.yaml").read_text(encoding="utf-8"))
    assert list(_CONVERTERS) == list(questions)
    assert {corpus.parent_alias for corpus in CORPORA} == set(HeartsConnector().metadata().parents)


def test_the_benchmark_renderer_rejects_a_task_of_another_dataset():
    with pytest.raises(TimeFValidationError, match="HEARTS has no answer format"):
        render(make_dataset().tasks[0], HeartsPromptRenderer(signal_renderer=BasicPromptRenderer()))


def test_a_build_joins_the_corpora_in_order_and_names_their_parents(tmp_path):
    connector = HeartsConnector()
    card = connector.metadata()
    registry = tmp_path / "registry"
    source_ids = {"coswara": "coswara-one", "coughvid": "coughvid-one"}
    for alias, release in card.parents.items():
        original = TimeFDataset(
            metadata=card.model_copy(
                update={"dataset_id": release.dataset_id, "dataset_version": release.version, "parents": {}}
            )
        )
        source_id = source_ids.get(alias, f"{alias}-one")
        original.add_record(Record(sources=(Source(name="recording"),), metadata={"source_record_id": source_id}))
        store_dataset(original, registry)

    files = {folder: tmp_path / "cases" / folder for folder in _CONVERTERS}
    for directory in files.values():
        directory.mkdir(parents=True)
    cough = {"subject_id": "one", "sr": 48000, "audio": np.array([0.25, -0.5], dtype=np.float32), "GT": False}
    survey = {"subject_id": "one", "symptoms": {"cough": True}, "GT": "healthy"}
    for index in (10, 9):
        path = files["coughvid/cough_detection_good_qual"] / f"{index}.pkl"
        path.write_bytes(pickle.dumps(cough))
    path = files["coswara/cough_covid_status_classification_symptoms_only"] / "0.pkl"
    path.write_bytes(pickle.dumps(survey))

    with open_parents(card, LocalRegistry(registry)) as context:
        built = store_dataset(connector.compose(files, context), registry, values_backend=connector.values_backend)
    with TimeFReader.open(built) as reader:
        tasks = list(reader.iter_tasks())
        assert [(task.metadata["corpus"], task.metadata["testcase_idx"]) for task in tasks] == [
            ("coswara", 0),
            ("coughvid", 9),
            ("coughvid", 10),
        ]
        assert tasks[1].inputs[0].metadata["parent_dataset"] == "epfl/coughvid@1.0.0"
        assert tasks[1].inputs[0].signals[0].to_numpy().tolist() == [0.25, -0.5]
