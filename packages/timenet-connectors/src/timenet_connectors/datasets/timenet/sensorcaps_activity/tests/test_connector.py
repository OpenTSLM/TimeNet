import numpy as np
import pytest

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, TimeSeriesSpec
from timenet_connectors.datasets.timenet.sensorcaps_activity import SensorCapsActivityConnector, connector


def _window(dataset, corpus, label, last_sample=1.0):
    signals = []
    for sensor in ("accelerometer", "gyroscope"):
        for axis in "xyz":
            values = np.arange(60, dtype=np.float32)
            if sensor == "gyroscope" and axis == "z":
                values[-1] = last_sample
            signals.append(
                Signal.from_irregular(
                    values,
                    name=f"{sensor}_{axis}",
                    spec=TimeSeriesSpec(spec_type=sensor, name=sensor, dtype="float32", unit_value=None),
                    time_offsets_us=np.arange(60, dtype=np.int64) * 100_000,
                )
            )
    dataset.add_record(
        Record(
            sources=[Source("IMU", signals=signals)],
            annotations=[Annotation("source_dataset", value=corpus), Annotation("activity_summary", value=label)],
        )
    )


def test_deduplication_uses_all_channels_and_rejects_conflicting_labels():
    dataset = TimeFDataset(metadata=SensorCapsActivityConnector().metadata())
    _window(dataset, "pamap2", "lying")
    _window(dataset, "motion", "sitting")
    _window(dataset, "motion", "sitting")
    _window(dataset, "motion", "walking", last_sample=2.0)
    windows = connector._unique_windows(dataset.records)
    assert [(window.record_id, window.activity) for window in windows] == [(2, "sitting"), (4, "walking")]

    _window(dataset, "motion", "standing")
    with pytest.raises(TimeNetConnectorError, match="Conflicting activities"):
        connector._unique_windows(dataset.records)
