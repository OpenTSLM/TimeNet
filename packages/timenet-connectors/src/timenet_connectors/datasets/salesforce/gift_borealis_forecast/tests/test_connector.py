from datetime import datetime

import numpy as np
import pyarrow as pa

from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_borealis_forecast.connector import BorealisForecastConnector


def test_only_hours_without_an_original_reading_become_missing():
    power = pa.array(np.ones(7447, dtype=np.float32))
    row = GiftEvalRow("home3", datetime(2011, 1, 3, 19), "H", targets=(power,), past_covariates=())

    (series,) = BorealisForecastConnector().series(row)

    ((_, values),) = series.targets
    # The recording stops from 2011-03-12 01:00 to 2011-03-13 00:00, and the clock skips the hour that ends at 03:00.
    assert np.flatnonzero(np.isnan(values.to_numpy())).tolist() == [*range(1614, 1638), 1640]
