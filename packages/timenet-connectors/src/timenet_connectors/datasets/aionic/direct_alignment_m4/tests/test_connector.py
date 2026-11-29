import numpy as np

from timenet_connectors.datasets.aionic.direct_alignment_m4.connector import DirectAlignmentM4Connector, M4Description
from timenet_connectors.datasets.opentslm.m4_caption.connector import M4CaptionSeries, M4Frequency


def test_targets_round_trip_to_source_float32_and_preserve_full_history():
    values = np.asarray([0.1, 17.25, -12.125, 100001.01, 0, 0.000123, 17.25, 8, 9, 10], dtype=np.float32)
    series = M4CaptionSeries("M1", M4Frequency.MONTHLY, values, "Unused caption")
    description = M4Description(series)
    record = description.create_record()
    assert record.signals[0].to_numpy().tobytes() == values.tobytes()
    assert len(record.signals[0].to_numpy()) == len(values)
    for answer in description.reference().answers:
        assert np.float32(answer.value).tobytes() == values[answer.sources[0].index].tobytes()
    assert M4Description(series, view=1).reference().answers != description.reference().answers


def test_metadata_uses_a_new_dataset_identity():
    assert DirectAlignmentM4Connector().metadata().dataset_id == "aionic/direct-alignment-m4"


def test_readable_m4_uses_channel_zero_without_changing_float32_targets():
    values = np.asarray([0.1, 17.25, -12.125, 100001.01, 0, 0.000123, 17.25, 8, 9, 10], dtype=np.float32)
    description = M4Description(M4CaptionSeries("M1", M4Frequency.MONTHLY, values, "Unused caption"))
    record = description.create_record()
    reference = description.reference().as_readable(record)
    assert all(answer.label.startswith("Time series channel 0, value ") for answer in reference.answers)
    assert record.signals[0].to_numpy().tobytes() == values.tobytes()
    for answer in reference.answers:
        assert answer.sources[0].channel == "value"
        assert np.float32(answer.value).tobytes() == values[answer.sources[0].index].tobytes()
