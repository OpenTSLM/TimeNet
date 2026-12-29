from pathlib import Path

import pytest

from timenet.errors import TimeNetConnectorError
from timenet.types import DatasetMetadata, MissingReason, MissingValues, TimeSeriesSpec
from timenet_connectors.bases.rdatasets import WEEKLY, BaseRdatasetsForecastConnector
from timenet_connectors.sources.forecasting import ForecastVariable


class _WeeklyConnector(BaseRdatasetsForecastConnector, table="demo/table", sha256="0" * 64):
    KEYS = ("Route",)
    TIME = "Week"
    CADENCE = WEEKLY
    VALUE = "Passengers"
    TARGET = ForecastVariable(
        name="passengers",
        spec=TimeSeriesSpec(
            spec_type="demo_passengers",
            name="Passengers",
            unit_value=None,
            missing=MissingValues(reason=MissingReason.NOT_RECORDED),
        ),
        description="the weekly passengers",
    )
    HELD_OUT_FROM = "1990 W10"

    def metadata(self) -> DatasetMetadata:
        return DatasetMetadata(
            dataset_id="demo/table", dataset_version="1.0.0", name="Demo", description="Demo", license="NONE"
        )


def _csv(tmp_path: Path, weeks: list[str]) -> Path:
    path = tmp_path / "table.csv"
    path.write_text("Route,Week,Passengers\n" + "".join(f"A-B,{week},{i}\n" for i, week in enumerate(weeks)))
    return path


def _weeks(year: int, first: int, last: int) -> list[str]:
    return [f"{year} W{week:02d}" for week in range(first, last + 1)]


def test_a_missing_week_becomes_null_and_the_held_out_weeks_are_not_stored(tmp_path):
    # 1989 has 52 ISO weeks. Week 51 has no row.
    weeks = [*_weeks(1989, 5, 50), "1989 W52", *_weeks(1990, 1, 20)]

    dataset = _WeeklyConnector().convert(_csv(tmp_path, weeks))

    values = dataset.records[0].sources[0].signals[0].to_arrow().to_pylist()
    assert values == [*range(46), None, *range(46, 56)]


def test_a_repeated_week_is_an_error(tmp_path):
    with pytest.raises(TimeNetConnectorError, match="repeated or out of order"):
        _WeeklyConnector().convert(_csv(tmp_path, [*_weeks(1989, 1, 40), "1989 W40"]))
