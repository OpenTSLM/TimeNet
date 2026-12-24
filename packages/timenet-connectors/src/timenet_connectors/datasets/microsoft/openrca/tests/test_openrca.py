from dataclasses import asdict
import hashlib
from pathlib import Path

import pytest

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.registry import LocalRegistry
from timenet.testing.prompt_snapshots import assert_prompt_snapshot
from timenet.types import TimeInterval, TimeOrigin, TimeSeriesSpec
from timenet_connectors.datasets.microsoft.openrca import OpenRCAConnector, OpenRCAPromptRenderer
from timenet_connectors.datasets.microsoft.openrca.questions import questions
from timenet_connectors.datasets.microsoft.openrca_telemetry import (
    Deployment,
    OpenRCATelemetryConnector,
    RecordingDay,
    iter_telemetry,
)


_SAMPLES = Path(__file__).parent / "samples"


def _bank_cpu_sample() -> Source:
    # Four MG02 observations were taken at and around the two boundaries of task 50.
    origin_us = 1_614_787_199_628_000
    timestamps_s = (1614857280, 1614857400, 1614859200, 1614859260)
    signal = Signal.from_irregular(
        [26.3366, 26.6007, 26.3442, 25.9147],
        time_offsets_us=[stamp * 1_000_000 - origin_us for stamp in timestamps_s],
        name="value",
        spec=TimeSeriesSpec(spec_type="cpu", name="CPU", unit_value=None, dtype="float64"),
    )
    group = Source("MG02 CPU", metadata={"cmdb_id": "MG02", "kpi_name": "OSLinux-CPU_CPU_CPUCpuUtil"}, signals=[signal])
    return Source("metric/metric_container.csv", sources=[group])


def _parent(root: Path) -> LocalRegistry:
    parent = TimeFDataset(metadata=OpenRCATelemetryConnector().metadata())
    for day in (
        RecordingDay(Deployment.BANK, "2021_03_04"),
        RecordingDay(Deployment.BANK, "2021_03_06"),
        RecordingDay(Deployment.MARKET_1, "2022_03_20"),
        RecordingDay(Deployment.MARKET_2, "2022_03_20"),
        RecordingDay(Deployment.TELECOM, "2020_04_11"),
    ):
        # The first March 4 trace was recorded 372 ms before local midnight.
        lead_us = 372_000 if day.date == "2021_03_04" else 0
        prefix = f"{day.system}/telemetry/{day.date}/"
        sources = []
        for path in sorted(OpenRCATelemetryConnector.SOURCE_FILES):
            if not path.startswith(prefix):
                continue
            if day.date == "2021_03_04" and path.endswith("/metric_container.csv"):
                sources.append(_bank_cpu_sample())
            else:
                signal = Signal.from_irregular(
                    [1.0],
                    time_offsets_us=[0],
                    name="value",
                    spec=TimeSeriesSpec(spec_type="sample", name="Sample", unit_value=None),
                )
                sources.append(Source(path.removeprefix(prefix), signals=[signal]))
        parent.add_record(
            Record(
                start_time=TimeOrigin(day.midnight_us - lead_us),
                time_span=TimeInterval.micros(0, 86_400_000_000 + lead_us),
                sources=sources,
                metadata=asdict(day),
            )
        )
    store_dataset(parent, root)
    return LocalRegistry(root)


def test_questions_on_shared_recordings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, update_prompt_snapshots: bool):
    registry = _parent(tmp_path / "registry")
    files = {name: _SAMPLES / name for name in OpenRCAConnector.SOURCE_FILES}
    monkeypatch.setattr(
        OpenRCAConnector,
        "DIGESTS",
        {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in files.items()},
    )
    connector = OpenRCAConnector()
    with open_parents(connector.metadata(), registry) as context:
        child = connector.compose(files, context)
        early, bank, repeat, midnight, market, other, _, telecom = child.tasks
        assert early.inputs[0].metadata["date"] == "2021_03_06"
        assert bank.inputs[0] is repeat.inputs[0]
        assert market.inputs[0] is not other.inputs[0]
        window = next(a for a in bank.input_annotations if a.key == "incident_window")
        assert window is next(a for a in repeat.input_annotations if a.key == "incident_window")
        assert isinstance(window.span, TimeInterval)
        assert window.span == TimeInterval.micros(70_200_372_000, 72_001_372_000)
        (cpu,) = iter_telemetry(bank.inputs[0], "metric/metric_container.csv", window=window.span, cmdb_id="MG02")
        assert cpu["value"].to_pylist() == [26.6007, 26.3442]
        last = next(a.span for a in midnight.input_annotations if a.key == "incident_window")
        assert last == TimeInterval.micros(84_600_000_000, 86_400_000_000)
        assert bank.metadata["time_tolerance_seconds"] == 60
        assert "time_tolerance_seconds" not in repeat.metadata
        # The shared check_prompt_snapshots helper is not used, because its fixture would hold full days of
        # telemetry (GBs): these tasks have no scope that limits the stored values. Only table names are read by
        # the renderer, so small stand-in recordings are enough.
        for task, number, title in (
            (bank, 50, "Bank · Two failures in the same interval"),
            (market, 137, "Market · Component and reason"),
            (telecom, 285, "Telecom · Reason with deployment map"),
        ):
            assert_prompt_snapshot(
                task,
                OpenRCAPromptRenderer(),
                Path(__file__).parent / "prompt_snapshots" / str(number),
                update=update_prompt_snapshots,
                title=title,
                dataset="microsoft/openrca@2.0.0",
            )


def test_disagreement_with_official_scoring_points(tmp_path: Path):
    bank = _SAMPLES / "Bank"
    query = tmp_path / "query.csv"
    query.write_text((bank / "query.csv").read_text().replace("component is MG02", "component is MG01"))
    with pytest.raises(TimeNetConnectorError, match="row 1: scoring points disagree"):
        list(questions(query, bank / "record.csv", Deployment.BANK))
