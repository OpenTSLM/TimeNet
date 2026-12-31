from datetime import datetime

import numpy as np
import pyarrow as pa

from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_cdc_fluview_who_nrevss_forecast.connector import (
    CdcFluViewLabForecastConnector,
)


def _series(item_id: str, specimens: np.ndarray):
    row = GiftEvalRow(item_id, datetime(2000, 1, 1), "W", (pa.array(specimens),) * 4, ())
    return list(CdcFluViewLabForecastConnector().series(row))


def test_state_series_drop_season_totals_and_mark_unreported_weeks():
    specimens = np.arange(1, 271, dtype="float32")
    specimens[5] = 0
    specimens[[238, *range(262, 270)]] = 9999

    (series,) = _series("states_Alabama", specimens)

    values = series.targets[0][1].to_pylist()
    assert values == [*range(1, 6), None, *range(7, 239), *range(240, 263)]
    assert series.metadata["start"] == "2010-10-03T00:00:00"


def test_hhs_regions_start_after_the_weeks_of_census_divisions():
    specimens = np.arange(1, 1360, dtype="float32")

    (region_1,) = _series("hhs_Region 1", specimens)
    (region_10,) = _series("hhs_Region 10", specimens)

    assert len(region_1.targets[0][1]) == 1359
    assert region_10.targets[0][1][0].as_py() == 575
    assert region_10.metadata["start"] == "2008-09-28T00:00:00"
