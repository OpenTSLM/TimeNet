"""The same metric names are selected for every incident on a deployment."""

from collections.abc import Iterator
from dataclasses import dataclass

from timenet.dataset import Record, Signal
from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.microsoft.openrca_telemetry import Deployment, RecordingDay


@dataclass(frozen=True)
class _Table:
    name: str
    component_key: str
    metric_key: str | None
    metrics: tuple[str, ...]


_BANK = (
    _Table("app", "tc", None, ("mrt", "sr")),
    _Table(
        "container",
        "cmdb_id",
        "kpi_name",
        (
            "OSLinux-CPU_CPU_CPUCpuUtil",
            "OSLinux-OSLinux_MEMORY_MEMORY_MEMUsedMemPerc",
            "OSLinux-OSLinux_LOCALDISK_LOCALDISK-sda_DSKRead",
            "OSLinux-OSLinux_LOCALDISK_LOCALDISK-sdb_DSKRead",
            "OSLinux-OSLinux_FILESYSTEM_-_FSUsedSpace",
            "OSLinux-OSLinux_NETWORK_NETWORK_TotalTcpConnNum",
            "JVM-Memory_7778_JVM_Memory_HeapMemoryUsage",
            "JVM-Memory_7779_JVM_Memory_HeapMemoryUsage",
            "JVM-Operating System_7778_JVM_JVM_CPULoad",
            "JVM-Operating System_7779_JVM_JVM_CPULoad",
        ),
    ),
)
_MARKET = (
    _Table("service", "service", None, ("mrt", "sr")),
    _Table(
        "container",
        "cmdb_id",
        "kpi_name",
        (
            "container_cpu_usage_seconds",
            "container_memory_usage_MB",
            "container_fs_reads_MB./dev/vda",
            "container_fs_writes_MB./dev/vda",
            "container_network_receive_packets_dropped.eth0",
        ),
    ),
    _Table(
        "node",
        "cmdb_id",
        "kpi_name",
        (
            "system.cpu.pct_usage",
            "system.mem.pct_usage",
            "system.disk.pct_usage",
            "system.io.r_s",
            "system.io.w_s",
            "system.tcp.retrans_pct",
        ),
    ),
)
_TELECOM = (
    _Table("app", "serviceName", None, ("avg_time", "succee_rate")),
    _Table("container", "cmdb_id", "name", ("container_cpu_used", "container_mem_used")),
    _Table("node", "cmdb_id", "name", ("CPU_util_pct", "Memory_used_pct", "Disk_await", "Recv_total")),
    _Table("service", "cmdb_id", "name", ("CPU_Used_Pct", "MEM_Used_Pct", "On_Off_State", "Sess_Connect")),
)
_PANELS = {
    Deployment.BANK: _BANK,
    Deployment.MARKET_1: _MARKET,
    Deployment.MARKET_2: _MARKET,
    Deployment.TELECOM: _TELECOM,
}


@dataclass(frozen=True)
class Metric:
    """One signal is identified by its source component and original metric name."""

    signal: Signal
    caption: str


def select_metrics(record: Record) -> Iterator[Metric]:
    """Metrics are selected from the recording without access to questions or answers.

    Yields:
        Every available component for each configured measurement.

    Raises:
        TimeNetConnectorError: If a table, identifier or configured measurement is missing.
    """
    day = RecordingDay.from_record(record)
    sources = {source.name: source for source in record.sources}
    for table in _PANELS[day.system]:
        name = f"metric/metric_{table.name}.csv"
        if name not in sources:
            raise TimeNetConnectorError(f"{day}: missing {name}")
        missing = set(table.metrics)
        for group in sources[name].sources:
            component = group.metadata.get(table.component_key)
            if not isinstance(component, str) or not component:
                raise TimeNetConnectorError(f"{day}: missing {table.component_key} in {name}")
            for signal in group.signals:
                metric = group.metadata.get(table.metric_key) if table.metric_key else signal.name
                if not isinstance(metric, str) or not metric:
                    raise TimeNetConnectorError(f"{day}: missing metric name in {name}")
                if metric in table.metrics:
                    missing.discard(metric)
                    yield Metric(signal, f"{component} / {metric}")
        if missing:
            raise TimeNetConnectorError(f"{day}: missing metrics in {name}: {sorted(missing)}")
