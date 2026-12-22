import pickle

import numpy as np
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.types import InputModality, TimeSeriesSpec, read_values
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.corpus import CoughvidCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import (
    corpus_composed_from_registry,
    store_original_release,
)


_DIRECTORY = "coughvid/cough_detection_good_qual"


@pytest.fixture(params=["webm", "ogg"])
def corpus_registry_and_case(tmp_path, request):
    corpus = CoughvidCorpus({_DIRECTORY: TASKS[_DIRECTORY]})
    signal = Signal(
        name="audio",
        data=np.array([0.25, -0.5, 1.01], dtype=np.float32),
        time_axis=RegularAxis.from_rate_hz(48000),
        spec=TimeSeriesSpec(
            spec_type="audio", name="Audio", dtype="float32", modality=InputModality.AUDIO, unit_value=None
        ),
    )
    original = Record(
        sources=(Source(name="Audio", signals=(signal,)),),
        metadata={"source_record_id": "coughvid-recording", "filename": f"recording.{request.param}"},
    )
    registry = tmp_path / "registry"
    store_original_release(registry, corpus, [original])
    case = {
        "subject_id": "recording",
        "sr": 48000,
        "audio": np.array([0.25, -0.5, 32767 / 32768], dtype=np.float32),
        "GT": True,
    }
    _write_case(tmp_path / "cases", case)
    return corpus, registry, tmp_path / "cases", case


def _write_case(cases, case):
    folder = cases / _DIRECTORY
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "0.pkl").write_bytes(pickle.dumps(case))


def test_child_holds_the_quantized_benchmark_waveform(corpus_registry_and_case):
    corpus, registry, cases, _ = corpus_registry_and_case
    with corpus_composed_from_registry(corpus, registry, cases) as child:
        audio = child.tasks[0].inputs[0].signals[0]
        assert audio.to_numpy().tolist() == [0.25, -0.5, 32767 / 32768]
        assert audio.metadata["parent_dataset"] == "epfl/coughvid@1.0.0"
        assert child.tasks[0].inputs[0].metadata["parent_record"] == "coughvid-recording"
        assert read_values(child.tasks[0].targets) == ("true",)
        path = store_dataset(child, registry, values_backend=ValuesBackend.ZARR)
    with TimeFReader.open(path) as reader:
        (restored,) = reader.iter_tasks()
        assert restored.inputs[0].signals[0].to_numpy().tolist() == [0.25, -0.5, 32767 / 32768]


def test_different_waveform_is_rejected(corpus_registry_and_case):
    corpus, registry, cases, payload = corpus_registry_and_case
    payload["audio"][0] = 0.5
    _write_case(cases, payload)
    with (
        corpus_composed_from_registry(corpus, registry, cases) as child,
        pytest.raises(TimeNetConnectorError, match="do not reproduce"),
    ):
        child.tasks[0].inputs[0].signals[0].to_arrow()
