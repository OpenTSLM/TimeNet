from datetime import datetime
import hashlib
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.registry import LocalRegistry
from timenet.testing.prompt_snapshots import assert_prompt_snapshot
from timenet.types import TimeInterval, TimeOrigin, TimeSeriesSpec
from timenet.types.clock import unix_us
from timenet_connectors.datasets.microsoft.openrca import OpenRCAConnector, OpenRCAPromptRenderer
from timenet_connectors.datasets.microsoft.openrca.connector import _CANDIDATES
from timenet_connectors.datasets.microsoft.openrca.questions import questions
from timenet_connectors.datasets.microsoft.openrca_telemetry import OpenRCATelemetryConnector


_SAMPLES = Path(__file__).parent / "samples"


def _parent(root: Path) -> LocalRegistry:
    parent = TimeFDataset(metadata=OpenRCATelemetryConnector().metadata())
    for system, day in (
        ("Bank", "2021_03_04"),
        ("Bank", "2021_03_06"),
        ("Market/cloudbed-1", "2022_03_20"),
        ("Market/cloudbed-2", "2022_03_20"),
        ("Telecom", "2020_04_11"),
    ):
        midnight = datetime.strptime(day, "%Y_%m_%d").replace(tzinfo=ZoneInfo("Asia/Shanghai"))
        prefix = f"{system}/telemetry/{day}/"
        sources = []
        for path in sorted(OpenRCATelemetryConnector.SOURCE_FILES):
            if path.startswith(prefix):
                signal = Signal.from_irregular(
                    [1.0],
                    time_offsets_us=[0],
                    name="value",
                    spec=TimeSeriesSpec(spec_type="sample", name="Sample", unit_value=None),
                )
                sources.append(Source(path.removeprefix(prefix), signals=[signal]))
        parent.add_record(
            Record(
                start_time=TimeOrigin(unix_us(midnight)),
                time_span=TimeInterval.micros(0, 86_400_000_000),
                sources=sources,
                metadata={"system": system, "date": day, "timezone": "Asia/Shanghai"},
            )
        )
    store_dataset(parent, root)
    return LocalRegistry(root)


def test_questions_on_shared_recordings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, update_prompt_snapshots: bool):
    registry = _parent(tmp_path / "registry")
    files = {name: _SAMPLES / name for name in OpenRCAConnector.SOURCE_FILES}
    digests = {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in files.items()}
    monkeypatch.setattr(OpenRCAConnector, "DIGESTS", digests)
    connector = OpenRCAConnector()
    with open_parents(connector.metadata(), registry) as context:
        child = connector.compose(files, context)
        early, bank, repeat, market, other, _, telecom = child.tasks
        assert early.inputs[0].metadata["date"] == "2021_03_06"
        assert bank.inputs[0] is repeat.inputs[0]
        assert market.inputs[0] is not other.inputs[0]
        interval = next(a.span for a in bank.input_annotations if a.key == "incident_window")
        assert interval == TimeInterval.micros(70_200_000_000, 72_001_000_000)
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
        list(questions(query, bank / "record.csv", _CANDIDATES["Bank"]))
