import pickle

import numpy as np
import pytest
import soxr  # ty: ignore[unresolved-import] - connector dependency

from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeFFormatError
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import InputModality, TimeSeriesSpec, read_values
from timenet_connectors.datasets.cstr.vctk.connector import VctkConnector
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts_vctk.connector import HeartsVctkConnector, _derive_record
from timenet_connectors.datasets.yang_ai_lab.hearts_vctk.release import TASKS


@pytest.fixture
def parent_and_cases(tmp_path):
    values = np.sin(np.arange(4800) / 37).astype(np.float32)
    signal = Signal(
        name="audio",
        data=values,
        time_axis=RegularAxis.from_rate_hz(48000),
        spec=TimeSeriesSpec(
            spec_type="audio", name="Audio", dtype="float32", unit_value=None, modality=InputModality.AUDIO
        ),
    )
    parent = TimeFDataset(metadata=VctkConnector().metadata())
    parent.add_record(
        record=Record(
            metadata={"source_record_id": "vctk-p225_001_mic1"}, sources=(Source(name="mic1", signals=(signal,)),)
        )
    )
    second = Signal(name="audio", data=-values, time_axis=signal.time_axis, spec=signal.spec)
    parent.add_record(
        record=Record(
            metadata={"source_record_id": "vctk-p225_001_mic2"}, sources=(Source(name="mic2", signals=(second,)),)
        )
    )
    registry = tmp_path / "registry"
    store_dataset(parent, registry)
    folder = tmp_path / "cases/vctk/waveform_temporal_direction_detection"
    folder.mkdir(parents=True)
    downsampled = soxr.resample(values, 48000, 16000, quality="HQ")
    for index in (0, 1):
        (folder / f"{index}.pkl").write_bytes(
            pickle.dumps(
                {
                    "speaker_id": "p225",
                    "recording_id": "p225_p225_001",
                    "GT": index,
                    "waveform": downsampled if index == 0 else -downsampled[::-1],
                }
            )
        )
    return registry, tmp_path / "cases", downsampled


def test_resampled_forward_and_reversed_copies_roundtrip(parent_and_cases):
    registry, cases, expected = parent_and_cases
    connector = HeartsVctkConnector()
    with open_parents(connector.metadata(), LocalRegistry(registry)) as context:
        child = connector.compose([cases], context)
        assert [read_values(task.targets) for task in child.tasks] == [("forward",), ("reversed",)]
        np.testing.assert_array_equal(child.tasks[0].inputs[0].signals[0].to_numpy(), expected)
        np.testing.assert_array_equal(child.tasks[1].inputs[0].signals[0].to_numpy(), -expected[::-1])
        assert child.tasks[1].inputs[0].metadata["parent_record"] == "vctk-p225_001_mic2"
        store_dataset(child, registry)
    with TimeFReader(open_local_version(registry / "cstr/vctk/1.0.0")) as reader:
        assert next(reader.iter_records()).signals[0].n_values == 4800


def test_mismatched_waveform_fails(parent_and_cases):
    registry, cases, expected = parent_and_cases
    path = cases / "vctk/waveform_temporal_direction_detection/0.pkl"
    path.write_bytes(
        pickle.dumps({"speaker_id": "p225", "recording_id": "p225_p225_001", "GT": 0, "waveform": expected + 0.1})
    )
    connector = HeartsVctkConnector()
    with open_parents(connector.metadata(), LocalRegistry(registry)) as context:
        child = connector.compose([cases], context)
        with pytest.raises(TimeFFormatError, match="do not reproduce"):
            child.tasks[0].inputs[0].signals[0].to_arrow()


def test_missing_parent_audio_is_rejected(tmp_path):
    directory = "vctk/waveform_temporal_direction_detection"
    case = Case(directory, TASKS[directory], 0, tmp_path / "0.pkl", {})
    original = Record(metadata={"source_record_id": "vctk-empty"}, sources=(Source(name="mic1"),))
    with pytest.raises(TimeFFormatError, match="no audio"):
        _derive_record(case, original, reverse=False)


def test_inconsistent_speaker_cannot_select_a_valid_recording(parent_and_cases):
    registry, cases, expected = parent_and_cases
    path = cases / "vctk/waveform_temporal_direction_detection/0.pkl"
    path.write_bytes(
        pickle.dumps({"speaker_id": "p226", "recording_id": "p226_p225_001", "GT": 0, "waveform": expected})
    )
    connector = HeartsVctkConnector()
    with (
        open_parents(connector.metadata(), LocalRegistry(registry)) as context,
        pytest.raises(TimeFFormatError, match="does not match speaker"),
    ):
        connector.compose([cases], context)
