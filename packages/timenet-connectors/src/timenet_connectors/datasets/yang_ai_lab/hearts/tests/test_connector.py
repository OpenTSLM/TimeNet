"""Tests for the connector that joins the corpus folders of the HEARTS release."""

import pickle

import numpy as np

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import open_parents, store_dataset
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry
from timenet.types import InputModality, TimeSeriesSpec, read_values
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsConnector
from timenet_connectors.datasets.yang_ai_lab.hearts.connector import CASES, CORPORA
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.corpus import CoswaraCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.release import TASKS as COSWARA_TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.corpus import CoughvidCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.release import TASKS as COUGHVID_TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import store_original_release


_SURVEY = "coswara/cough_covid_status_classification_symptoms_only"
_COUGH = "coughvid/cough_detection_good_qual"


def _write_case(cases, directory, payload):
    folder = cases / directory
    folder.mkdir(parents=True)
    (folder / "0.pkl").write_bytes(pickle.dumps(payload))


def test_each_corpus_reads_the_parent_that_the_card_declares_for_it():
    card = HeartsConnector().metadata()
    # The task IDs of existing consumers follow this order.
    assert [corpus.parent_alias for corpus in CORPORA] == ["cgmacros", "coswara", "coughvid", "harespod", "vctk"]
    assert {corpus.parent_alias for corpus in CORPORA} == set(card.parents)


def test_cases_of_two_corpora_are_joined_in_release_order_from_their_own_parents(tmp_path, monkeypatch):
    survey_only = CoswaraCorpus({_SURVEY: COSWARA_TASKS[_SURVEY]})
    cough = CoughvidCorpus({_COUGH: COUGHVID_TASKS[_COUGH]})
    monkeypatch.setattr("timenet_connectors.datasets.yang_ai_lab.hearts.connector.CORPORA", (survey_only, cough))
    registry = tmp_path / "registry"
    participant = Record(
        sources=(Source(name="Participant metadata"),),
        metadata={"source_record_id": "coswara-participant", "cough": "True"},
    )
    audio = Signal(
        name="audio",
        data=np.array([0.25, -0.5, 0.125], dtype=np.float32),
        time_axis=RegularAxis.from_rate_hz(48000),
        spec=TimeSeriesSpec(
            spec_type="audio", name="Audio", dtype="float32", modality=InputModality.AUDIO, unit_value=None
        ),
    )
    recording = Record(
        sources=(Source(name="Audio", signals=(audio,)),),
        metadata={"source_record_id": "coughvid-recording", "filename": "recording.wav"},
    )
    originals = {"coswara": [participant], "coughvid": [recording]}
    for corpus in CORPORA:
        store_original_release(registry, corpus, originals.get(corpus.parent_alias, []))
    cases = tmp_path / "cases"
    _write_case(cases, _SURVEY, {"subject_id": "participant", "symptoms": {"cough": True}, "GT": "healthy"})
    _write_case(
        cases,
        _COUGH,
        {"subject_id": "recording", "sr": 48000, "audio": np.array([0.25, -0.5, 0.125], dtype=np.float32), "GT": False},
    )

    connector = HeartsConnector()
    with open_parents(connector.metadata(), LocalRegistry(registry)) as context:
        combined = connector.compose({CASES: cases}, context)
        path = store_dataset(combined, registry, values_backend=connector.values_backend)
    with TimeFReader.open(path) as reader:
        tasks = list(reader.iter_tasks())
        assert [read_values(task.targets) for task in tasks] == [("healthy",), ("false",)]
        assert tasks[0].metadata["parent_dataset"] == "iiscleap/coswara@1.0.0"
        assert tasks[1].inputs[0].metadata["parent_dataset"] == "epfl/coughvid@1.0.0"
        assert tasks[1].inputs[0].signals[0].to_numpy().tolist() == [0.25, -0.5, 0.125]
