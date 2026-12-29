from datetime import datetime

import numpy as np
import pyarrow as pa

from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_sceaux_forecast import CONNECTOR


def test_hours_without_a_reading_are_missing_and_others_are_kept():
    power = np.arange(34_223, dtype=np.float32)
    row = GiftEvalRow("Sceaux", datetime(2007, 1, 1), "H", (pa.array(power),), ())

    (series,) = CONNECTOR().series(row)

    kept = series.targets[0][1].to_numpy()
    missing = np.isnan(kept)
    # The minute file has no reading from 01:00 on 28 April to 14:00 on 30 April 2007. Step 0 starts on 31 December
    # 2006 at 23:00, so these are the steps 2810 to 2870.
    np.testing.assert_array_equal(np.flatnonzero(missing[2800:2880]) + 2800, np.arange(2810, 2871))
    assert missing.sum() == 430
    np.testing.assert_array_equal(kept[~missing], power[~missing])
