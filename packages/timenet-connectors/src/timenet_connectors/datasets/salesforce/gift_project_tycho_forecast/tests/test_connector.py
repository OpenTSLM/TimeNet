from datetime import datetime

import numpy as np
import pyarrow as pa
import pytest

from timenet.errors import TimeNetConnectorError
from timenet_connectors.bases.gift_eval import GiftEvalRow
from timenet_connectors.datasets.salesforce.gift_project_tycho_forecast import CONNECTOR


def _series(item_id: str, start: datetime):
    (series,) = CONNECTOR().series(GiftEvalRow(item_id, start, "W", (pa.array(np.arange(30, dtype=np.float32)),), ()))
    return series


@pytest.mark.parametrize(
    ("item_id", "start", "removed"),
    [
        ("OH_OHIO_STATE_GIARDIASIS_CASES", datetime(2006, 8, 13), [2]),
        ("KS_WICHITA_CITY_PNEUMONIA AND INFLUENZA_DEATHS", datetime(1988, 6, 26), list(range(1, 22))),
        # The series starts inside the wrong period, or after it.
        ("IL_CHICAGO_CITY_PNEUMONIA AND INFLUENZA_DEATHS", datetime(1990, 12, 9), [0, 1, 2]),
        ("ME_PORTLAND_CITY_CHICKENPOX [VARICELLA]_CASES", datetime(1925, 4, 12), []),
        # The same week of another disease.
        ("OH_OHIO_STATE_CRYPTOSPORIDIOSIS_CASES", datetime(2006, 8, 13), []),
    ],
)
def test_only_wrong_weeks_are_removed(item_id, start, removed):
    ((_, counts),) = _series(item_id, start).targets
    assert np.flatnonzero(np.isnan(counts.to_numpy())).tolist() == removed


def test_identifier_gives_place_and_disease():
    series = _series("LA_NEW ORLEANS_CITY_TUBERCULOSIS [PHTHISIS PULMONALIS]_DEATHS", datetime(1890, 7, 27))
    ((variable, _),) = series.targets
    assert variable.description == "the weekly number of reported deaths from tuberculosis in one US city"
    assert (series.metadata["state"], series.metadata["place"]) == ("LA", "NEW ORLEANS")
    with pytest.raises(TimeNetConnectorError):
        _series("LA_NEW ORLEANS_CITY_PLAGUE_DEATHS", datetime(1890, 7, 27))
