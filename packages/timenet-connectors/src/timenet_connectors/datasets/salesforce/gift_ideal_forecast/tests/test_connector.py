from datetime import datetime

import pyarrow as pa

from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_ideal_forecast.connector import CONNECTOR


def test_series_blanks_only_the_filled_hours():
    # home273 has no reading in its first 177 hours of 2018 nor in hour 267. The hours around them have one.
    values = pa.array([0.5] * 268, type=pa.float32())
    row = GiftEvalRow("home273", datetime(2018, 1, 1), "H", (values,), ())

    (series,) = CONNECTOR().series(row)

    ((_, observed),) = series.targets
    assert [step for step, value in enumerate(observed.to_pylist()) if value is None] == [*range(177), 267]
    assert series.metadata["start"] == "2017-12-31T23:00:00"
