import pickle

import numpy as np
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.types import InputModality, TimeSeriesSpec, ureg
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.corpus import CoswaraCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import (
    corpus_composed_from_registry,
    store_original_release,
)


_WITH_SYMPTOMS = "coswara/cough_covid_status_classification_with_symptoms"
_SYMPTOMS_ONLY = "coswara/cough_covid_status_classification_symptoms_only"
_STEREO = np.array([[0.25, -0.5], [0.5, 0.25], [0, 0]], dtype=np.float32)


def _participant(cough: str) -> Record:
    """The participant record of the original release. The survey gives each symptom as text."""
    return Record(
        sources=(Source(name="Participant metadata"),),
        metadata={"source_record_id": "coswara-participant", "covid_status": "healthy", "cough": cough, "mp": ""},
    )


def _recording(*, with_audio: bool = True) -> Record:
    """A stereo recording of the original release, or a recording whose file was empty."""
    audio = Signal(
        name="audio",
        data=_STEREO,
        time_axis=RegularAxis.from_rate_hz(48000),
        spec=TimeSeriesSpec(
            spec_type="audio_2ch",
            name="Audio waveform",
            dtype="float32",
            unit_value=ureg.dimensionless,
            modality=InputModality.AUDIO,
            value_shape=(2,),
            dimension_names=("channel",),
        ),
    )
    return Record(
        sources=(Source(name="cough-heavy", signals=(audio,) if with_audio else ()),),
        metadata={"source_record_id": "coswara-participant-cough-heavy"},
    )


@pytest.fixture
def corpus_and_cases(tmp_path):
    corpus = CoswaraCorpus({directory: TASKS[directory] for directory in (_WITH_SYMPTOMS, _SYMPTOMS_ONLY)})
    case = {
        "subject_id": "participant",
        "audio_type": "cough-heavy",
        "data": {"signal": _STEREO.mean(axis=1), "sr": 48000, "quality": 2},
        "symptoms": {"cough": True, "mp": False},
        "GT": "healthy",
    }
    _write_case(tmp_path / "cases", _WITH_SYMPTOMS, case)
    _write_case(
        tmp_path / "cases", _SYMPTOMS_ONLY, {"subject_id": "participant", "symptoms": {"cough": True}, "GT": "healthy"}
    )
    return corpus, tmp_path / "cases", case


def _store_original(registry, corpus, records):
    # The original release holds stereo recordings, which only the Zarr backend stores.
    store_original_release(registry, corpus, records, values_backend=ValuesBackend.ZARR)


def _write_case(cases, directory, case):
    folder = cases / directory
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "0.pkl").write_bytes(pickle.dumps(case))


def test_mono_child_and_symptoms_only_roundtrip(corpus_and_cases, tmp_path):
    corpus, cases, _ = corpus_and_cases
    registry = tmp_path / "registry"
    _store_original(registry, corpus, [_participant("True"), _recording()])
    with corpus_composed_from_registry(corpus, registry, cases) as dataset:
        assert len(dataset.tasks) == 2
        audio = next(task for task in dataset.tasks if task.inputs)
        np.testing.assert_array_equal(audio.inputs[0].signals[0].to_numpy(), [-0.125, 0.375, 0])
        assert audio.inputs[0].metadata["parent_record"] == "coswara-participant-cough-heavy"
        # The survey abbreviation ``mp`` is written as a full name, because a prompt shows the key.
        assert [annotation.key for annotation in audio.input_annotations] == ["cough", "muscle_pain"]
        symptoms = next(task for task in dataset.tasks if not task.inputs)
        assert symptoms.metadata["parent_dataset"] == "iiscleap/coswara@1.0.0"
        assert symptoms.metadata["parent_participant"] == "coswara-participant"
        path = store_dataset(dataset, registry, values_backend=ValuesBackend.ZARR)
    with TimeFReader.open(path) as reader:
        assert len(tuple(reader.iter_tasks())) == 2


def test_mismatched_symptoms_are_rejected(corpus_and_cases, tmp_path):
    corpus, cases, payload = corpus_and_cases
    registry = tmp_path / "registry"
    _store_original(registry, corpus, [_participant("True"), _recording()])
    payload["symptoms"]["cough"] = False
    _write_case(cases, _WITH_SYMPTOMS, payload)
    with (
        pytest.raises(TimeNetConnectorError, match="symptom"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass


def test_empty_parent_audio_is_rejected(corpus_and_cases, tmp_path):
    corpus, cases, _ = corpus_and_cases
    registry = tmp_path / "registry"
    _store_original(registry, corpus, [_participant("True"), _recording(with_audio=False)])
    with (
        pytest.raises(TimeNetConnectorError, match="no audio"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass


def test_unknown_survey_value_cannot_confirm_a_negative_symptom(corpus_and_cases, tmp_path):
    corpus, cases, payload = corpus_and_cases
    registry = tmp_path / "registry"
    _store_original(registry, corpus, [_participant("unknown"), _recording()])
    payload["symptoms"]["cough"] = False
    _write_case(cases, _WITH_SYMPTOMS, payload)
    with (
        pytest.raises(TimeNetConnectorError, match="unexpected Coswara symptom"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass
