"""Published schema-v2 releases remain readable without changing their bytes."""

import hashlib

import pyarrow as pa
import pytest

from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeFFormatError, TimeFFormatVersionError
from timenet.format.control_reader import DuckDBControlReader
from timenet.format.control_writer import DuckDBControlWriter
from timenet.format.duckdb import check_control_schema, connect_control
from timenet.format.storage import StorageSources
from timenet.format.stored_values import PackedValueWriter
from timenet.types import (
    AnswerTask,
    ClassificationTask,
    DatasetMetadata,
    Label,
    LabelSet,
    License,
    Split,
    TimeSeriesSpec,
    Version,
    ureg,
)


@pytest.fixture
def published_v2(tmp_path):
    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="org/schema-v2",
            dataset_version=Version(1, 2, 0),
            name="Published v2",
            description="Fixed tasks",
            license=License.MIT,
        )
    )
    signal = Signal.from_loader(
        name="channel",
        spec=TimeSeriesSpec(spec_type="voltage", name="Voltage", unit_value=ureg.millivolt),
        time_axis=RegularAxis.from_rate_hz(1),
        n_values=2,
        loader=lambda: pa.array([1.0, 2.0], type=pa.float32()),
    )
    record = dataset.add_record(record=Record(sources=(Source(name="source", signals=(signal,)),)))
    dataset.add_tasks(
        tasks=[
            AnswerTask(inputs=(record,), prompt="Question (a) yes (b) no", targets=("(a)",), split=Split.TEST),
            ClassificationTask(
                inputs=(record,),
                prompt="Classify",
                targets=("b",),
                split=Split.TRAIN,
                label_set=LabelSet([Label(name="b", description="Second"), "a"], ordered=True),
            ),
        ]
    )
    path = tmp_path / "control.duckdb"
    DuckDBControlWriter(path, external=PackedValueWriter(tmp_path, StorageSources())).write_hierarchy(dataset)
    # Reproduce the two tables of schema v2. All other control tables are identical.
    with connect_control(path) as connection:
        connection.execute("CREATE TABLE old_labels AS SELECT 'stage' AS name, labels, multi_label FROM label_sets")
        connection.execute("ALTER TABLE tasks ADD COLUMN label_set VARCHAR")
        connection.execute("UPDATE tasks SET label_set = 'stage' WHERE label_set_id IS NOT NULL")
        connection.execute("ALTER TABLE tasks DROP COLUMN label_set_id")
        connection.execute("DROP TABLE label_sets")
        connection.execute("ALTER TABLE old_labels RENAME TO label_sets")
        connection.execute("UPDATE control_metadata SET value = '2' WHERE key = 'schema_version'")
    return path


def test_reads_v2_tasks_without_mutating_published_file(published_v2):
    before = hashlib.sha256(published_v2.read_bytes()).digest()
    with DuckDBControlReader(published_v2) as reader:
        tasks = reader.read_tasks(reader.read_records())
        assert [(task.id, task.prompt, task.targets, task.split) for task in tasks] == [
            (1, "Question (a) yes (b) no", ("(a)",), Split.TEST),
            (2, "Classify", ("b",), Split.TRAIN),
        ]
        classification = tasks[1]
        assert isinstance(classification, ClassificationTask)
        labels = classification.label_set
        assert labels.names == ("b", "a")
        assert labels.labels[0].description == "Second"
        assert labels.ordered
        assert [(annotation.key, annotation.value) for annotation in labels.annotations] == [("name", "stage")]
    assert hashlib.sha256(published_v2.read_bytes()).digest() == before
    # Writing and auditing still require v3, even though the reader supports v2.
    with connect_control(published_v2, read_only=True) as connection, pytest.raises(TimeFFormatVersionError):
        check_control_schema(connection)


def test_missing_v2_label_set_is_rejected(published_v2):
    with connect_control(published_v2) as connection:
        connection.execute("UPDATE tasks SET label_set = 'missing' WHERE label_set IS NOT NULL")
    with pytest.raises(TimeFFormatError, match="missing label set 'missing'"):
        DuckDBControlReader(published_v2)


def test_duplicate_v2_label_set_is_rejected(published_v2):
    with connect_control(published_v2) as connection:
        connection.execute("INSERT INTO label_sets SELECT * FROM label_sets")
    with pytest.raises(TimeFFormatError, match="duplicated"):
        DuckDBControlReader(published_v2)
