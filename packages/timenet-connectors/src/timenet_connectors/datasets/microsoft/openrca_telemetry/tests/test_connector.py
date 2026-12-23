import hashlib
from pathlib import Path

import pytest

from timenet.errors import TimeNetDownloadError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import TimeInterval
from timenet_connectors.datasets.microsoft.openrca_telemetry import (
    Deployment,
    OpenRCATelemetryConnector,
    RecordingDay,
    iter_telemetry,
)


def test_metric_identity_and_event_order_survive_storage(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    rows = {
        "metric/metric_container.csv": (
            "timestamp,cmdb_id,kpi_name,value\n"
            "1614787260,Tomcat01,cpu,9.25\n"
            "1614787200,Tomcat01,memory,8000\n"
            "1614787200,Tomcat02,cpu,52\n"
            "1614787200,Tomcat01,cpu,7\n"
        ),
        "trace/trace_span.csv": (
            "timestamp,cmdb_id,parent_id,span_id,trace_id,duration\n"
            "1614787200100,Mysql01,01,02,a,3\n"
            "1614787199628,Tomcat01,,01,a,9\n"
            "1614787200100,Mysql01,01,03,a,1\n"
        ),
    }
    files = {}
    for name, text in rows.items():
        path = tmp_path / Path(name).name
        path.write_text(text)
        files[f"Bank/telemetry/2021_03_04/{name}"] = path
    digests = {member: hashlib.sha256(path.read_bytes()).hexdigest() for member, path in files.items()}
    monkeypatch.setattr(OpenRCATelemetryConnector, "DIGESTS", digests)
    release = OpenRCATelemetryConnector().convert(files).write(path=tmp_path / "registry")
    with TimeFReader(open_local_version(release)) as reader:
        (record,) = reader.iter_records()
        day = RecordingDay.from_record(record)
        assert day == RecordingDay(Deployment.BANK, "2021_03_04")
        assert day.midnight_us == 1614787200000000
        assert record.start_time.timestamp == 1614787199628000
        tables = {table.name: table for table in record.sources}
        metrics = {source.name: source.signals[0] for source in tables["metric/metric_container.csv"].sources}
        assert {k: v.to_arrow().to_pylist() for k, v in metrics.items()} == {
            "cmdb_id=Tomcat01, kpi_name=cpu": [7, 9.25],
            "cmdb_id=Tomcat02, kpi_name=cpu": [52],
            "cmdb_id=Tomcat01, kpi_name=memory": [8000],
        }
        assert metrics["cmdb_id=Tomcat01, kpi_name=cpu"].time_offsets_us().tolist() == [372000, 60372000]
        (events,) = iter_telemetry(record, "trace/trace_span.csv", window=TimeInterval.micros(1, 472001))
        assert events["span_id"].to_pylist() == ["02", "03"]
        assert events["duration"].to_pylist() == [3, 1]
        assert events["unix_us"].to_pylist() == [1614787200100000] * 2
        (cpu,) = iter_telemetry(
            record,
            "metric/metric_container.csv",
            cmdb_id="Tomcat01",
            kpi_name="cpu",
            window=TimeInterval.micros(0, 60372000),
        )
        assert cpu["value"].to_pylist() == [7]


def test_changed_file_is_rejected_before_parsing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    member = "Bank/telemetry/2021_03_04/metric/metric_container.csv"
    monkeypatch.setattr(OpenRCATelemetryConnector, "DIGESTS", {member: OpenRCATelemetryConnector.DIGESTS[member]})
    path = tmp_path / "short.csv"
    path.write_text("timestamp,cmdb_id,kpi_name,value\n1614787200,Tomcat01,cpu,7\n")
    with pytest.raises(TimeNetDownloadError, match=r"metric_container\.csv: checksum mismatch"):
        OpenRCATelemetryConnector().convert({member: path})
