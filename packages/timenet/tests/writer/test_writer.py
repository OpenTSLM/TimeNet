from dataclasses import dataclass
import json
import shutil

import duckdb
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import IrregularAxis, RegularAxis
from timenet.errors import TimeFValidationError
from timenet.manifest import TIMEF_FORMAT_VERSION, Manifest
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import make_dataset
from timenet.types import (
    Annotation,
    AnswerTask,
    ClassificationTask,
    DatasetMetadata,
    LabelSet,
    License,
    TimeSeriesSpec,
    Version,
    ureg,
)
from timenet.writer import TimeFWriter
from timenet.writer.encodings import applied_matches, values_encoding_of
from timenet.writer.value_encoding import ValueEncoding


LABELS = LabelSet(["x"])


def _written(tmp_path, dataset=None, **kwargs):
    dataset = dataset if dataset is not None else make_dataset()
    dataset.derive_schema()
    with TimeFWriter(tmp_path, dataset, **kwargs) as writer:
        writer.write()
    return tmp_path / dataset.metadata.dataset_id / str(dataset.metadata.dataset_version)


@dataclass
class _Offsets:
    """An offsets loader whose dataclass ``==`` compares NumPy arrays, which have no single truth value."""

    us: np.ndarray

    def __call__(self) -> pa.Array:
        return pa.array(self.us)


def test_signals_that_share_an_irregular_axis_through_separate_array_loaders_write(tmp_path):
    offsets = np.array([0, 5_000, 9_000], dtype=np.int64)
    axis = IrregularAxis.spanning(offsets.tolist())
    spec = TimeSeriesSpec(spec_type="env", name="Environment", unit_value=ureg.dimensionless)
    signals = tuple(
        Signal.from_loader(
            name=name,
            spec=spec,
            time_axis=axis,
            n_values=3,
            loader=lambda: pa.array([1.0, 2.0, 3.0], type=pa.float32()),
            time_offsets_loader=_Offsets(offsets.copy()),
        )
        for name in ("temperature", "humidity")
    )
    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="demo/shared-axis",
            dataset_version=Version(1, 0, 0),
            name="Shared axis",
            description="d",
            license=License.MIT,
        )
    )
    dataset.add_record(record=Record(sources=(Source(name="Station", signals=signals),)))

    with TimeFReader(open_local_version(_written(tmp_path, dataset))) as reader:
        (record,) = reader.read().records
    assert [signal.time_offsets_us().tolist() for signal in record.signals] == [offsets.tolist()] * 2


# ---- layout & manifest ------------------------------------------------------------------------


def test_writes_expected_layout(tmp_path):
    version_dir = _written(tmp_path)
    assert (version_dir / "manifest.json").exists()
    parts = Manifest.model_validate_json((version_dir / "manifest.json").read_text()).files.all_parts()
    assert "control.duckdb" in parts
    assert any(path.startswith("time_series/") for path in parts)
    for rel in parts:
        assert (version_dir / rel).exists()


def test_manifest_is_valid_and_matches_dataset(tmp_path):
    version_dir = _written(tmp_path)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    assert manifest.dataset_id == "timenet/hello-world"
    assert manifest.timef_format_version == TIMEF_FORMAT_VERSION
    assert manifest.counts.records == 3
    assert len(manifest.dataset_schema.time_series_specs) == 2
    # files listed in the manifest all exist
    for rel in manifest.files.all_parts():
        assert (version_dir / rel).exists()


def test_the_manifest_schema_lists_the_annotation_keys_of_streamed_label_sets(tmp_path):
    dataset = make_dataset()
    record = dataset.records[0]
    streamed = TimeFDataset.from_parts(
        metadata=dataset.metadata,
        records=dataset.records,
        tasks=(),
        schema=dataset.derive_schema(),
        last_ids=dataset.last_ids,
    )
    label_set = LabelSet(["x"], annotations=(Annotation(key="label_set_note", value="letters"),))
    task = ClassificationTask(inputs=(record,), targets=("x",), label_set=label_set)
    streamed.set_task_stream([ClassificationTask], lambda: iter((task,)))

    version_dir = _written(tmp_path, streamed)

    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    assert "label_set_note" in [descriptor.key for descriptor in manifest.dataset_schema.annotations]


def test_manifest_counts_match_the_control_database(tmp_path):
    version_dir = _written(tmp_path)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())

    def row_count(connection, query):
        row = connection.execute(query).fetchone()
        assert row is not None
        return row[0]

    with duckdb.connect(str(version_dir / "control.duckdb"), read_only=True) as connection:
        assert manifest.counts.records == row_count(connection, "SELECT count(*) FROM records")
        assert manifest.counts.sources == row_count(connection, "SELECT count(*) FROM sources")
        assert manifest.counts.signals == row_count(connection, "SELECT count(*) FROM signals")
        assert manifest.counts.axes == row_count(connection, "SELECT count(*) FROM axes")
        assert manifest.counts.annotation_contents == row_count(connection, "SELECT count(*) FROM annotation_contents")
        assert manifest.counts.annotation_occurrences == row_count(
            connection, "SELECT count(*) FROM annotation_occurrences"
        )
        assert manifest.counts.signal_chunks == row_count(connection, "SELECT count(*) FROM signal_chunks")
        assert manifest.counts.signals_by_spec == dict(
            connection.execute("SELECT spec_type, count(*) FROM signals GROUP BY spec_type").fetchall()
        )


def test_manifest_has_per_file_checksum_and_size(tmp_path):
    version_dir = _written(tmp_path)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    parts = manifest.files.all_files()
    assert parts, "expected file descriptors"
    assert all(part.checksum.startswith("sha256:") for part in parts)
    assert all(part.size > 0 for part in parts)


def test_manifest_data_files_are_lists_of_parts(tmp_path):
    version_dir = _written(tmp_path)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    assert len(manifest.files.control) == 1
    raw_files = json.loads((version_dir / "manifest.json").read_text())["files"]
    assert set(raw_files) == {"control", "time_series", "payloads"}
    for key in ("control", "time_series"):
        assert isinstance(raw_files[key], list), f"{key} should serialize as a JSON array"
        for entry in raw_files[key]:
            assert set(entry) == {"path", "checksum", "size"}, f"{key} entries are {{path, checksum, size}}"


# ---- shard schema & encodings -----------------------------------------------------------------


def test_values_carry_the_selected_encoding(tmp_path):
    version_dir = _written(tmp_path)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    assert manifest.value_encoding, "the manifest should record what each modality was encoded with"
    for shard in version_dir.glob("time_series/part-*.parquet"):
        pf = pq.ParquetFile(shard)
        spec_types = set(pf.read(columns=["spec_type"]).column("spec_type").to_pylist())
        assert len(spec_types) == 1, "shards are single-modality so one encoding always fits"
        selected = ValueEncoding(manifest.value_encoding[spec_types.pop()])
        assert applied_matches(selected, values_encoding_of(str(shard)))


# ---- chunk splitting --------------------------------------------------------------------------


def test_long_series_splits_into_multiple_chunks(tmp_path):
    # Tiny chunk cap forces the long hello_world series to split.
    version_dir = _written(tmp_path, chunk_max_bytes=64, row_group_target_bytes=64)
    with duckdb.connect(str(version_dir / "control.duckdb"), read_only=True) as connection:
        index = connection.execute("SELECT signal_id, chunk_index FROM signal_chunks").fetchall()
    chunks_per_series: dict[str, set] = {}
    for signal_id, chunk_index in index:
        chunks_per_series.setdefault(signal_id, set()).add(chunk_index)
    assert any(len(chunks) > 1 for chunks in chunks_per_series.values())


def test_index_offsets_resolve_to_values(tmp_path):
    version_dir = _written(tmp_path, chunk_max_bytes=64, row_group_target_bytes=64)
    with duckdb.connect(str(version_dir / "control.duckdb"), read_only=True) as connection:
        row = connection.execute(
            """SELECT value_path, chunk_major_index, chunk_minor_index, n_values
               FROM signal_chunks ORDER BY signal_id, chunk_index LIMIT 1"""
        ).fetchone()
    assert row is not None
    value_path, major_index, minor_index, n_values = row
    shard = pq.ParquetFile(version_dir / value_path)
    chunk = shard.read_row_group(major_index).column("values")[minor_index]
    assert len(chunk) == n_values


def test_shard_rotation_leaves_no_empty_trailing_shard(tmp_path):
    # Tiny shard cap forces a rotation on essentially every row group, including the last one.
    version_dir = _written(tmp_path, chunk_max_bytes=64, row_group_target_bytes=64, shard_target_bytes=64)
    manifest = Manifest.model_validate_json((version_dir / "manifest.json").read_text())
    assert manifest.files.time_series, "expected at least one shard"
    for part in manifest.files.time_series:
        assert pq.ParquetFile(version_dir / part.path).metadata.num_rows > 0, f"empty shard {part.path} published"


# ---- validation & commit protocol -------------------------------------------------------------


def test_write_derives_schema_automatically(tmp_path):
    dataset = make_dataset()
    assert dataset.schema is None
    with TimeFWriter(tmp_path, dataset) as writer:
        writer.write()
    assert dataset.schema is not None


def test_unknown_values_backend_rejected_before_staging(tmp_path):
    dataset = make_dataset()
    with pytest.raises(ValueError, match="values_backend"):
        TimeFWriter(tmp_path, dataset, values_backend="hdf5")
    assert not list(tmp_path.rglob("*.tmp-*"))


def test_recommit_raises_file_exists(tmp_path):
    _written(tmp_path)
    dataset = make_dataset()
    dataset.derive_schema()
    with pytest.raises(FileExistsError):
        TimeFWriter(tmp_path, dataset).__enter__()


def _replacement():
    dataset = make_dataset()
    dataset.records[0].annotate(Annotation(key="replaced", value=1))
    dataset.derive_schema()
    return dataset


def test_replace_publishes_over_a_committed_version_and_drops_the_old_one(tmp_path):
    version_dir = _written(tmp_path)
    with TimeFWriter(tmp_path, _replacement(), replace=True) as writer:
        writer.write()

    with TimeFReader(open_local_version(version_dir)) as reader:
        keys = {annotation.key for record in reader.read().records for annotation in record.annotations}
    assert "replaced" in keys
    assert [path.name for path in version_dir.parent.iterdir()] == [version_dir.name]


def test_the_staging_sweep_keeps_an_old_release_that_a_hard_kill_left(tmp_path):
    version_dir = _written(tmp_path)
    old = version_dir.with_name(f"{version_dir.name}.old-deadbeef")
    shutil.copytree(version_dir, old)
    with TimeFWriter(tmp_path, _replacement(), replace=True) as writer:
        writer.write()
    assert (old / "manifest.json").exists()


def test_manifest_written_last(tmp_path):
    seen_before_manifest = []
    dataset = make_dataset()
    dataset.derive_schema()

    def probe(event):
        version_dir = tmp_path / dataset.metadata.dataset_id / str(dataset.metadata.dataset_version)
        if event.stage != "commit":
            seen_before_manifest.append((version_dir / "manifest.json").exists())

    with TimeFWriter(tmp_path, dataset, progress_cb=probe) as writer:
        writer.write()
    # the committed manifest never appeared before the commit event
    assert not any(seen_before_manifest)


def test_abort_leaves_no_partial_dir(tmp_path):
    calls = {"n": 0}

    def bad_loader():
        calls["n"] += 1
        raise RuntimeError("boom")

    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="demo/boom",
            dataset_version=Version(1, 0, 0),
            name="Boom",
            description="d",
            license=License.MIT,
        )
    )
    spec = TimeSeriesSpec(
        spec_type="s",
        name="S",
        unit_value=ureg.dimensionless,
    )
    record = dataset.add_record(
        record=Record(
            sources=(
                Source(
                    name="Source",
                    signals=(
                        Signal.from_loader(
                            spec=spec, name="c", time_axis=RegularAxis.from_rate_hz(1), n_values=1, loader=bad_loader
                        ),
                    ),
                ),
            ),
        )
    )
    record.annotate(Annotation(key="k", value=1))
    dataset.add_task(task=ClassificationTask(label_set=LABELS, inputs=(record,), targets=("x",)))
    dataset.derive_schema()

    with pytest.raises(RuntimeError), TimeFWriter(tmp_path, dataset) as writer:
        writer.write()
    # no committed dir and no staging leftovers
    assert not (tmp_path / "demo/boom" / "1.0.0").exists()
    assert not list((tmp_path / "demo/boom").glob("*.tmp-*")) if (tmp_path / "demo/boom").exists() else True


def test_per_series_array_contract_enforced(tmp_path):
    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="demo/bad",
            dataset_version=Version(1, 0, 0),
            name="Bad",
            description="d",
            license=License.MIT,
        )
    )
    spec = TimeSeriesSpec(
        spec_type="s",
        name="S",
        unit_value=ureg.dimensionless,
    )

    # declares 5 observations, loader returns 3
    ts = Signal.from_loader(
        spec=spec,
        name="c",
        time_axis=RegularAxis.from_rate_hz(1),
        loader=lambda: pa.array([1.0, 2.0, 3.0], type=pa.float32()),
        n_values=5,
    )
    dataset.add_record(record=Record(sources=(Source(name="Source", signals=(ts,)),)))
    dataset.derive_schema()
    with pytest.raises(TimeFValidationError), TimeFWriter(tmp_path, dataset) as writer:
        writer.write()


def test_int32_guard_is_exposed():
    # The guard is a documented invariant; verify the constant/limit exists.
    # ruff: ignore[import-outside-top-level]
    from timenet.values_backends.parquet.writer import MAX_ELEMENTS_PER_ROW_GROUP

    assert MAX_ELEMENTS_PER_ROW_GROUP == 2**31


# ---- self-contained copies --------------------------------------------------------------------


def _values(dataset):
    return [signal.to_numpy().tolist() for record in dataset.records for signal in record.signals]


def test_a_self_contained_release_needs_no_other_release(tmp_path):
    base = _written(tmp_path / "base")
    with TimeFReader(open_local_version(base)) as reader:
        dataset = reader.read()
        expected = _values(dataset)
        copy = _written(tmp_path / "copy", dataset, self_contained=True)
    shutil.rmtree(base)

    with TimeFReader(open_local_version(copy)) as reader:
        assert _values(reader.read()) == expected


def test_a_self_contained_release_also_copies_time_offsets_and_long_texts(tmp_path):
    offsets = [0, 5_000, 9_000]
    signal = Signal.from_irregular(
        [1.0, 2.0, 3.0],
        time_offsets_us=offsets,
        spec=TimeSeriesSpec(spec_type="env", name="Environment", unit_value=ureg.dimensionless),
        name="temperature",
    )
    dataset = TimeFDataset(
        metadata=DatasetMetadata(
            dataset_id="demo/copy", dataset_version=Version(1, 0, 0), name="Copy", description="d", license=License.MIT
        )
    )
    record = dataset.add_record(record=Record(sources=(Source(name="Station", signals=(signal,)),)))
    prompt = "Why? " * 1000  # longer than the inline limit, so it goes to a payload file
    dataset.add_task(AnswerTask(inputs=(record,), prompt=prompt, targets="Because."))
    base = _written(tmp_path / "base", dataset)
    with TimeFReader(open_local_version(base)) as reader:
        copy = _written(tmp_path / "copy", reader.read(), self_contained=True)
    shutil.rmtree(base)

    with TimeFReader(open_local_version(copy)) as reader:
        restored = reader.read()
    assert restored.records[0].signals[0].time_offsets_us().tolist() == offsets
    assert restored.tasks[0].prompt == prompt


def _storage(release) -> tuple[int, str]:
    """Return the block size and the storage version of a release's control database."""
    with duckdb.connect(str(release / "control.duckdb"), read_only=True) as connection:
        block_size = connection.execute("SELECT block_size FROM pragma_database_size()").fetchall()[0][0]
        tags = connection.execute("SELECT tags FROM duckdb_databases() WHERE NOT internal").fetchall()[0][0]
    return block_size, tags["storage_version"]


def test_optimize_for_small_release_writes_smaller_files_that_read_the_same(tmp_path):
    default = _written(tmp_path / "default")
    small = _written(tmp_path / "small", optimize_for_small_release=True)

    assert _storage(default) == (262_144, "v1.0.0+")
    assert _storage(small) == (16_384, "v1.5.0+")
    assert (small / "control.duckdb").stat().st_size < (default / "control.duckdb").stat().st_size / 4
    assert len((small / "manifest.json").read_text().splitlines()) == 1
    with TimeFReader(open_local_version(default)) as one, TimeFReader(open_local_version(small)) as two:
        assert _values(two.read()) == _values(one.read())
        assert two.read_task_table() == one.read_task_table()
