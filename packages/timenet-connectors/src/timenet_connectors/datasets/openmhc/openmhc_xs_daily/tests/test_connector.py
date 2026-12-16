import pytest

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.openmhc.openmhc_daily import OpenMhcDailyConnector
from timenet_connectors.datasets.openmhc.openmhc_daily.tests.test_connector import _convert, _write_release
from timenet_connectors.datasets.openmhc.openmhc_xs_daily import OpenMhcXsDailyConnector


REVISION = OpenMhcXsDailyConnector().metadata().source_revision


def _xs_release(tmp_path, monkeypatch, *, version="xs"):
    root = _write_release(
        tmp_path / "release", version=version, revision=REVISION, splits="sharable_users_seed42_2026_xs.json"
    )
    monkeypatch.setenv("OPENMHC_DATA_DIR", str(root))
    monkeypatch.delenv("MHC_DATA_DIR", raising=False)
    return root


def test_has_its_own_card():
    xs, full = OpenMhcXsDailyConnector().metadata(), OpenMhcDailyConnector().metadata()
    assert xs.dataset_id == "openmhc/openmhc-xs-daily"
    assert full.dataset_id == "openmhc/openmhc-daily"
    assert xs.access_url != full.access_url  # each release has its own DOI and agreement


def test_converts_an_xs_release_like_the_full_one(tmp_path, monkeypatch):
    _xs_release(tmp_path, monkeypatch)
    records = list(_convert(tmp_path, OpenMhcXsDailyConnector()).records)
    assert [(r.metadata["participant"], r.metadata["first_day"]) for r in records] == [
        ("a", "2019-01-01"),
        ("a", "2019-01-04"),
        ("b", "2019-03-01"),
    ]
    assert [a.value for a in records[0].annotations if a.key == "split"] == ["train"]


def test_refuses_the_full_release(tmp_path, monkeypatch):
    _xs_release(tmp_path, monkeypatch, version="full")
    with pytest.raises(TimeNetConnectorError, match="not 'xs'"):
        OpenMhcXsDailyConnector().download(tmp_path / "cache")
