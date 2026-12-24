import pickle

import numpy as np
import pytest
import soxr  # ty: ignore[unresolved-import] - connector dependency

from timenet.dataset import Record, RegularAxis, Signal, Source
from timenet.engine import store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.types import InputModality, TimeSeriesSpec, read_value, read_values
from timenet.values_backends import ValuesBackend
from timenet_connectors.datasets.yang_ai_lab.hearts.tests.original_releases import (
    corpus_composed_from_registry,
    store_original_release,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.vctk.corpus import VctkCorpus


_DIRECTORY = "vctk/waveform_temporal_direction_detection"
_SPEC = TimeSeriesSpec(spec_type="audio", name="Audio", dtype="float32", unit_value=None, modality=InputModality.AUDIO)


def _microphone_recording(microphone, values=None):
    signals = (
        ()
        if values is None
        else (Signal(name="audio", data=values, time_axis=RegularAxis.from_rate_hz(48000), spec=_SPEC),)
    )
    return Record(
        metadata={"source_record_id": f"vctk-p225_001_{microphone}", "speaker": {"id": "p225", "accent": "English"}},
        sources=(Source(name=microphone, signals=signals),),
    )


def _write_case(cases, index, payload):
    folder = cases / _DIRECTORY
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{index}.pkl").write_bytes(pickle.dumps(payload))


@pytest.fixture
def corpus_registry_and_cases(tmp_path):
    corpus = VctkCorpus()
    values = np.sin(np.arange(4800) / 37).astype(np.float32)
    registry = tmp_path / "registry"
    originals = [_microphone_recording("mic1", values), _microphone_recording("mic2", -values)]
    store_original_release(registry, corpus, originals)
    downsampled = soxr.resample(values, 48000, 16000, quality="HQ")
    # The release selects the first microphone for case 0 and the second for case 1.
    for index, waveform in enumerate((downsampled, -downsampled[::-1])):
        payload = {"speaker_id": "p225", "recording_id": "p225_p225_001", "GT": index, "waveform": waveform}
        _write_case(tmp_path / "cases", index, payload)
    return corpus, registry, tmp_path / "cases", downsampled


def test_resampled_forward_and_reversed_copies_roundtrip(corpus_registry_and_cases):
    corpus, registry, cases, expected = corpus_registry_and_cases
    with corpus_composed_from_registry(corpus, registry, cases) as child:
        assert [read_values(task.targets) for task in child.tasks] == [("forward",), ("reversed",)]
        assert "Speaker: p225 (accent: English)." in (read_value(child.tasks[0].prompt) or "")
        np.testing.assert_array_equal(child.tasks[0].inputs[0].signals[0].to_numpy(), expected)
        np.testing.assert_array_equal(child.tasks[1].inputs[0].signals[0].to_numpy(), -expected[::-1])
        assert child.tasks[1].inputs[0].metadata["parent_record"] == "vctk-p225_001_mic2"
        path = store_dataset(child, registry, values_backend=ValuesBackend.ZARR)
    with TimeFReader.open(path) as reader:
        assert len(tuple(reader.iter_tasks())) == 2


def test_mismatched_waveform_fails(corpus_registry_and_cases):
    corpus, registry, cases, expected = corpus_registry_and_cases
    payload = {"speaker_id": "p225", "recording_id": "p225_p225_001", "GT": 0, "waveform": expected + 0.1}
    _write_case(cases, 0, payload)
    with (
        corpus_composed_from_registry(corpus, registry, cases) as child,
        pytest.raises(TimeNetConnectorError, match="do not reproduce"),
    ):
        child.tasks[0].inputs[0].signals[0].to_arrow()


def test_missing_parent_audio_is_rejected(corpus_registry_and_cases, tmp_path):
    corpus, _, cases, _ = corpus_registry_and_cases
    registry = tmp_path / "registry-without-audio"
    store_original_release(registry, corpus, [_microphone_recording("mic1"), _microphone_recording("mic2")])
    with (
        pytest.raises(TimeNetConnectorError, match="no audio"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass


def test_inconsistent_speaker_cannot_select_a_valid_recording(corpus_registry_and_cases):
    corpus, registry, cases, expected = corpus_registry_and_cases
    payload = {"speaker_id": "p226", "recording_id": "p226_p225_001", "GT": 0, "waveform": expected}
    _write_case(cases, 0, payload)
    with (
        pytest.raises(TimeNetConnectorError, match="does not match speaker"),
        corpus_composed_from_registry(corpus, registry, cases),
    ):
        pass
