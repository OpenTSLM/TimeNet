"""Reading one source out of the Caravan archive."""

import io
import math
import tarfile

import pytest

from timenet.errors import TimeNetConnectorError
from timenet_connectors.bases.caravan import BaseCaravanForecastConnector


class _Alps(BaseCaravanForecastConnector, source="alps"):
    pass


def _gauge_table(*gauge_ids):
    rows = [f'{gauge_id},"Inn, upper",Austria,47.1,10.2,60.5' for gauge_id in gauge_ids]
    return "\n".join(["gauge_id,gauge_name,country,gauge_lat,gauge_lon,area", *rows])


def _discharge(*days):
    return "\n".join(["date,snow,streamflow", *(f"{day},0.5,{value}" for day, value in days)])


def _write_archive(path, files):
    with tarfile.open(path, "w:gz") as tar:
        for name, text in files.items():
            member = tarfile.TarInfo(f"Caravan-csv/{name}")
            member.size = len(text.encode())
            tar.addfile(member, io.BytesIO(text.encode()))
    return path


ALPS_2 = _discharge(
    ("1999-12-30", ""), ("1999-12-31", "1.25"), ("2000-01-01", ""), ("2000-01-02", "0.0"), ("2000-01-03", "")
)
FILES = {
    "attributes/alps/attributes_other_alps.csv": _gauge_table("alps_1", "alps_2", "alps_3"),
    "attributes/coast/attributes_other_coast.csv": _gauge_table("coast_1"),
    "timeseries/csv/coast/coast_1.csv": _discharge(("2000-01-01", "7.0")),
    "timeseries/csv/alps/alps_1.csv": _discharge(("2000-01-01", "7.0")),
    "timeseries/csv/alps/alps_2.csv": ALPS_2,
    "timeseries/csv/alps/alps_3.csv": _discharge(("2000-01-01", "")),
}


def test_series_run_from_the_first_to_the_last_observed_day(tmp_path):
    [series] = _Alps().series(_write_archive(tmp_path / "caravan.tar.gz", FILES))

    # alps_1 and alps_3 have no two different values, and coast_1 belongs to another source.
    assert series.item_id == "alps_2"
    assert series.metadata["start"] == "1999-12-31"
    assert series.metadata["gauge_name"] == "Inn, upper"
    [(_, values)] = series.targets
    assert values.to_pylist() == pytest.approx([1.25, math.nan, 0.0], nan_ok=True)


@pytest.mark.parametrize(
    ("name", "text", "message"),
    [
        ("timeseries/csv/alps/alps_2.csv", ALPS_2.replace("2000-01-01", "2000-01-02"), "not consecutive"),
        ("timeseries/csv/alps/alps_2.csv", ALPS_2.replace("1.25", "-999.0"), "negative"),
        ("attributes/alps/attributes_other_alps.csv", _gauge_table("alps_1", "alps_2", "alps_3", "alps_4"), "alps_4"),
    ],
)
def test_a_broken_source_fails(tmp_path, name, text, message):
    archive = _write_archive(tmp_path / "caravan.tar.gz", {**FILES, name: text})

    with pytest.raises(TimeNetConnectorError, match=message):
        list(_Alps().series(archive))
