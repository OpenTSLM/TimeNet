import pytest

from timenet.dataset import OrdinalAxis, Record, Signal, Source
from timenet.errors import TimeFFormatError
from timenet.types import US_PER_S, LocalizationMode, TimeSeriesSpec, ureg
from timenet_connectors.bases.seizures import RecordingSeizures, SeizureInterval


def _record() -> Record:
    spec = TimeSeriesSpec(spec_type="eeg", name="EEG", unit_value=ureg.microvolt)
    return Record(
        sources=[Source("eeg", signals=[Signal.from_values([0.0], spec=spec, name="c", time_axis=OrdinalAxis())])]
    )


def _seconds(start: int, end: int) -> SeizureInterval:
    return SeizureInterval.from_whole_seconds(start, end)


def test_a_recording_with_no_seizure_gets_an_exhaustive_task_with_an_explicit_empty_target():
    seizures = RecordingSeizures(recording_id="r", duration_us=10 * US_PER_S, seizures=())
    task = seizures.create_localization_task(_record(), split=None)
    assert task.mode is LocalizationMode.EXHAUSTIVE
    assert task.targets == ()


def test_seizures_that_overlap_are_refused():
    with pytest.raises(TimeFFormatError, match="starts before the one before it ends"):
        RecordingSeizures(recording_id="r", duration_us=10 * US_PER_S, seizures=(_seconds(1, 5), _seconds(4, 6)))


def test_a_seizure_past_the_recording_end_is_refused():
    with pytest.raises(TimeFFormatError, match="ends after the recording"):
        RecordingSeizures(recording_id="r", duration_us=10 * US_PER_S, seizures=(_seconds(8, 11),))


def test_a_seizure_that_ends_before_it_starts_is_refused():
    with pytest.raises(TimeFFormatError, match="end after it starts"):
        _seconds(6, 6)
