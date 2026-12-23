from pathlib import Path

import pytest

from timenet import TimeNet
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, SignalPart, render
from timenet.registry import LocalRegistry
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    Split,
    TimeInterval,
    TimeOrigin,
    TimeSeriesSpec,
    read_value,
)
from timenet_connectors.datasets.aionic.openrca import DirectOpenRCAConnector
from timenet_connectors.datasets.microsoft.openrca import OpenRCAConnector


def _signal(name: str) -> Signal:
    return Signal.from_irregular(
        [1.0, 2.0, 3.0, 4.0, 5.0],
        time_offsets_us=[0, 1_800_000_000, 3_600_000_000, 5_400_500_000, 5_401_000_000],
        spec=TimeSeriesSpec(spec_type="sample", name="Sample", unit_value=None),
        name=name,
    )


def _table(name: str, component: str, *metrics: str) -> Source:
    return Source(
        f"metric/metric_{name}.csv",
        sources=[
            Source(metric, metadata={"cmdb_id": component, "name": metric}, signals=[_signal("value")])
            for metric in metrics
        ],
    )


_TWO = '{"1":{"root cause reason":"CPU fault"},"2":{"root cause reason":"db close"}}'


def _parent(root: Path, *, second_start: int = 3600) -> None:
    card = OpenRCAConnector().metadata().model_copy(update={"parents": {}})
    dataset = TimeFDataset(metadata=card)
    app = Source(
        "osb", metadata={"serviceName": "osb_001"}, signals=[_signal(n) for n in ("avg_time", "succee_rate", "num")]
    )
    record = dataset.add_record(
        Record(
            start_time=TimeOrigin(1586534400000000),
            time_span=TimeInterval.seconds(0, 86400),
            metadata={"system": "Telecom", "date": "2020_04_11", "timezone": "Asia/Shanghai"},
            sources=[
                Source("metric/metric_app.csv", sources=[app]),
                _table("container", "docker_001", "container_cpu_used", "container_mem_used"),
                _table("node", "os_001", "CPU_util_pct", "Memory_used_pct", "Disk_await", "Recv_total"),
                _table("service", "db_001", "CPU_Used_Pct", "MEM_Used_Pct", "On_Off_State", "Sess_Connect"),
                Source("trace/trace_span.csv", signals=[_signal("duration")]),
            ],
        )
    )
    facts = record.add_annotations(
        [
            Annotation("deployment", value="Telecom"),
            Annotation("components", value=["os_001", "docker_001", "db_001"]),
            Annotation("reasons", value=["CPU fault", "db close"]),
        ]
    )
    for start, target in [(0, '{"1":{"root cause reason":"CPU fault"}}'), (second_start, _TWO)]:
        window = record.annotate(Annotation("incident_window", span=TimeInterval.seconds(start, start + 1801)))
        dataset.add_task(
            AnswerTask(
                inputs=[record],
                input_annotations=(*facts, window),
                prompt="Identify the cause of each failure.",
                targets=target,
                split=Split.TEST,
                metadata={"requested_fields": ["root cause reason"]},
            )
        )
    store_dataset(dataset, root)


def test_scoped_prompts_survive_storage(tmp_path: Path):
    _parent(tmp_path)
    connector = DirectOpenRCAConnector()
    with open_parents(connector.metadata(), LocalRegistry(tmp_path)) as context:
        store_dataset(connector.compose(None, context), tmp_path)
    with TimeNet(sources=[tmp_path]).open("aionic/openrca@1.0.0") as reader:
        one, two = reader.iter_tasks(split=Split.TEST)
        assert isinstance(one, ClassificationTask)
        assert [label.name for label in one.label_set.labels] == ["CPU fault", "db close"]
        assert one.targets and read_value(one.targets[0]) == "CPU fault"
        assert one.scope == TimeInterval.seconds(0, 1801)
        assert isinstance(two, AnswerTask)
        assert two.targets and read_value(two.targets[0]) == _TWO
        assert one.inputs[0].id == two.inputs[0].id
        prompt = render(two, BasicPromptRenderer())
        series = {part.caption: part.signal for part in prompt.input if isinstance(part, SignalPart)}
        assert len(series) == 12
        assert "metric: osb_001 / num" not in series
        cpu = series["metric: docker_001 / container_cpu_used"]
        assert cpu.to_arrow().to_pylist() == [2, 3, 4]
        assert cpu.time_offsets_us().tolist() == [1_800_000_000, 3_600_000_000, 5_400_500_000]


def test_history_alone_cannot_stand_in_for_an_incident(tmp_path: Path):
    _parent(tmp_path, second_start=7200)
    connector = DirectOpenRCAConnector()
    with (
        open_parents(connector.metadata(), LocalRegistry(tmp_path)) as context,
        pytest.raises(TimeNetConnectorError, match="No selected measurements during"),
    ):
        connector.compose(None, context)
