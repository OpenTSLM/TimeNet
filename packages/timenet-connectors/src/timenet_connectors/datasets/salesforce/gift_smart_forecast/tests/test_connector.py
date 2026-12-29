from datetime import datetime

import numpy as np
import pyarrow as pa

from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_smart_forecast import CONNECTOR


def _removed_steps(item_id: str, start: datetime, steps: int) -> list[int]:
    row = GiftEvalRow(item_id, start, "H", (pa.array(np.ones(steps, dtype=np.float32)),), ())
    (series,) = CONNECTOR().series(row)
    return np.flatnonzero(np.isnan(series.targets[0][1].to_numpy(zero_copy_only=False))).tolist()


def test_only_unmeasured_hours_are_removed():
    """The steps are the positions of the hours without valid readings in the original files."""
    assert _removed_steps("HomeB", datetime(2014, 1, 1, 1), 26304) == [1610, 10346, 19250]
    assert _removed_steps("HomeG", datetime(2016, 1, 1, 1), 8398) == [1730]
    dropouts = [15966, 15967, *range(16093, 16100), 16596, 16597]
    assert _removed_steps("HomeF", datetime(2014, 1, 1, 1), 26304) == [1610, 10346, *dropouts, 19250]
