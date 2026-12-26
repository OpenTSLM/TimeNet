from collections.abc import Mapping, Sequence
from datetime import datetime, timedelta
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask, Split, TemporalLocalizationTask, TimeInterval
from timenet.types.text import read_value
from timenet_connectors.datasets.petrobras.three_w.connector import InstanceFile, ThreeWConnector
from timenet_connectors.datasets.petrobras.three_w.variables import VARIABLES


START = datetime(2017, 2, 1, 1, 2, 7)


def write_instance(
    root: Path, name: str, classes: Sequence[int | None], columns: Mapping[str, Sequence[object]] | None = None
) -> InstanceFile:
    """Write a file with the columns and types of the release.

    Variables are empty, the well is open and the rows are one second apart, unless ``columns`` says otherwise.
    """
    content: dict[str, Sequence[object]] = {
        "timestamp": [START + timedelta(seconds=second) for second in range(len(classes))],
        **{variable.name: [None] * len(classes) for variable in VARIABLES},
        "class": classes,
        "state": [None if code is None else 0 for code in classes],
        **(columns or {}),
    }
    types = {"timestamp": pa.timestamp("ns"), "class": pa.int16(), "state": pa.int16()}
    path = root / f"{name}.parquet"
    path.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(
        pa.table({column: pa.array(values, types.get(column, pa.float64())) for column, values in content.items()}),
        path,
    )
    return InstanceFile.from_path(path)


def convert(*files: InstanceFile) -> TimeFDataset:
    return ThreeWConnector().convert(list(files))


def intervals(record: Record, key: str) -> list[tuple[object, int, int]]:
    """Return the value, start and end in seconds of each interval annotation with the key."""
    found = []
    for annotation in record.annotations:
        if annotation.key == key:
            assert isinstance(annotation.span, TimeInterval)
            start, end = annotation.span.start_us // 1_000_000, annotation.span.exclusive_end // 1_000_000
            found.append((read_value(annotation.value), start, end))
    return found


def test_signals_keep_the_source_values_and_their_gaps(tmp_path):
    readings = {"P-TPT": [1.5e7, None, 1.6e7], "T-TPT": [-999.0, 114.2, 114.1]}
    record = convert(write_instance(tmp_path, "0/WELL-00002_20170201010207", [None, 0, 0], readings)).records[0]

    signals = {signal.name: signal for signal in record.walk_signals()}
    assert {name: signal.to_arrow().to_pylist() for name, signal in signals.items()} == readings
    assert {name: signal.null_count for name, signal in signals.items()} == {"P-TPT": 1, "T-TPT": 0}
    assert {name: str(signal.spec.unit_value) for name, signal in signals.items()} == {
        "P-TPT": "pascal",
        "T-TPT": "degree_Celsius",
    }


def test_expert_labels_become_intervals_and_unlabelled_seconds_stay_unlabelled(tmp_path):
    file = write_instance(
        tmp_path,
        "2/WELL-00013_20170329010229",
        [None, None, 0, 102, 102, 2],
        {"state": [None, None, 0, 0, 1, 1]},
    )
    dataset = convert(file)
    record = dataset.records[0]

    assert intervals(record, "event_phase") == [("normal", 2, 3), ("transient", 3, 5), ("steady", 5, 6)]
    assert intervals(record, "well_status") == [("Open", 2, 4), ("Shut-In", 4, 6)]
    classification, localization = dataset.tasks
    assert isinstance(classification, ClassificationTask)
    assert [read_value(target) for target in classification.targets or ()] == ["Spurious Closure of DHSV"]
    assert isinstance(localization, TemporalLocalizationTask)
    assert [read_value(annotation.value) for annotation in localization.target_annotations] == ["transient"]


def test_instance_without_the_label_of_its_event_gets_no_task(tmp_path):
    dataset = convert(
        write_instance(tmp_path, "9/WELL-00010_20180517000402", [None, 0, 0]),
        write_instance(tmp_path, "0/WELL-00010_20180517000402", [None, 0, 0]),
    )

    assert len(dataset.records) == 2
    assert [task.inputs[0].metadata["instance"] for task in dataset.tasks] == ["0/WELL-00010_20180517000402"]


def test_instances_with_the_same_file_name_stay_apart(tmp_path):
    # The release numbers its simulations from 1 again in each folder.
    dataset = convert(
        write_instance(tmp_path, "3/SIMULATED_00001", [3, 3]),
        write_instance(tmp_path, "5/SIMULATED_00001", [0, 5]),
    )

    assert {
        task.inputs[0].metadata["instance"]: [read_value(target) for target in task.targets or ()]
        for task in dataset.tasks
    } == {"3/SIMULATED_00001": ["Severe Slugging"], "5/SIMULATED_00001": ["Rapid Productivity Loss"]}


def test_hand_drawn_instances_are_left_out(tmp_path):
    dataset = convert(
        write_instance(tmp_path, "1/DRAWN_00001", [0, 101, 1]),
        write_instance(tmp_path, "1/SIMULATED_00001", [0, 101, 1]),
    )

    assert [record.metadata["instance"] for record in dataset.records] == ["1/SIMULATED_00001"]


def test_well_decides_the_split_and_simulations_are_for_training(tmp_path):
    names = {
        "0/WELL-00001_20170201010207": Split.TEST,
        "4/WELL-00001_20170301010207": Split.TEST,
        "0/WELL-00003_20170201010207": Split.VALIDATION,
        "0/WELL-00002_20170201010207": Split.TRAIN,
        "6/SIMULATED_00001": Split.TRAIN,
    }
    dataset = convert(*(write_instance(tmp_path, name, [int(name[0])] * 2) for name in names))

    assert {task.inputs[0].metadata["instance"]: task.split for task in dataset.tasks} == names


@pytest.mark.parametrize(
    ("classes", "columns", "message"),
    [
        ([0, 105], {}, "class 105 does not belong to 'Spurious Closure of DHSV'"),
        ([0, 2], {"state": [0, 9]}, "unknown well status"),
        ([0, 2], {"timestamp": [START, START + timedelta(seconds=2)]}, "not one second apart"),
    ],
    ids=["label-of-another-event", "unknown-status", "irregular-timestamps"],
)
def test_source_that_breaks_an_assumption_is_rejected(tmp_path, classes, columns, message):
    file = write_instance(tmp_path, "2/WELL-00013_20170329010229", classes, columns)
    with pytest.raises(TimeNetConnectorError, match=message):
        convert(file)
