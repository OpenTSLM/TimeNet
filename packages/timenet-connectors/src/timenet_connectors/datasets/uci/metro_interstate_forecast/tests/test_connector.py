from timenet_connectors.datasets.uci.metro_interstate_forecast.connector import _read_counts, _series


def test_series_follow_real_hours_and_split_at_the_long_gap(tmp_path):
    path = tmp_path / "traffic.csv"
    rows = [
        ("2016-03-13 01:00:00", 10),
        ("2016-03-13 03:00:00", 30),
        ("2016-03-13 03:00:00", 30),
        ("2016-03-13 05:00:00", 50),
        ("2016-11-06 00:00:00", 1),
        ("2016-11-06 01:00:00", 2),
        ("2016-11-06 02:00:00", 3),
    ]
    path.write_text("date_time,traffic_volume\n" + "".join(f"{time},{count}\n" for time, count in rows))

    spring, autumn = _series(_read_counts(path))

    assert spring.targets[0][1].to_pylist() == [10, 30, None, 50]
    assert autumn.targets[0][1].to_pylist() == [1, None, None, 3]
    assert autumn.metadata["start"] == "2016-11-06T00:00:00-05:00"
