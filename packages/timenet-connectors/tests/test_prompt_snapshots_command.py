from pathlib import Path
import shutil

from typer.testing import CliRunner

from timenet.errors import TimeFValidationError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import SNAPSHOT_RENDERERS, make_dataset
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter
from timenet_connectors.builder.cli import app as build_app
from timenet_connectors.discovery import connector_dir
from timenet_connectors.prompt_snapshots import ConnectorSnapshots


runner = CliRunner()
_RENDERER_NAME = next(iter(SNAPSHOT_RENDERERS))
"""The folder of one snapshot renderer, whichever renderers SNAPSHOT_RENDERERS holds."""


def _list_tasks(snapshots: ConnectorSnapshots, task_ids: list[int]) -> None:
    """Write prompt_snapshots.yaml with the tasks, each described as "Task <id>."."""
    entries = "".join(f"  - id: {task_id}\n    description: Task {task_id}.\n" for task_id in task_ids)
    (snapshots.tests_dir / "prompt_snapshots.yaml").write_text(f"tasks:\n{entries}")


def _hello_world_snapshots(tmp_path: Path, task_ids: list[int]) -> ConnectorSnapshots:
    """A snapshots folder with the hello-world card, which matches the dataset of make_dataset()."""
    directory = tmp_path / "connector"
    (directory / "tests").mkdir(parents=True)
    shutil.copy(connector_dir("timenet/hello-world") / "dataset.yaml", directory / "dataset.yaml")
    snapshots = ConnectorSnapshots(directory)
    _list_tasks(snapshots, task_ids)
    return snapshots


def _run_refresh(snapshots: ConnectorSnapshots, registry: Path):
    return runner.invoke(
        build_app,
        ["prompt-snapshots", str(snapshots.connector_dir), "--refresh-fixture", "--local-registry", str(registry)],
    )


def _run_render(snapshots: ConnectorSnapshots):
    return runner.invoke(build_app, ["prompt-snapshots", str(snapshots.connector_dir)])


def _files(directory: Path) -> dict[str, bytes]:
    return {
        path.relative_to(directory).as_posix(): path.read_bytes() for path in directory.rglob("*") if path.is_file()
    }


def _registry_with_a_build(tmp_path: Path) -> Path:
    registry = tmp_path / "registry"
    dataset = make_dataset()
    dataset.derive_schema()
    with TimeFWriter(registry, dataset) as writer:
        writer.write()
    return registry


def test_extracts_the_fixture_and_writes_the_snapshots(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [5, 1])
    registry = _registry_with_a_build(tmp_path)

    result = _run_refresh(snapshots, registry)

    assert result.exit_code == 0, result.output
    shutil.rmtree(registry)
    with TimeFReader(open_local_version(snapshots.fixture_release_dir())) as reader:
        assert reader.metadata.dataset_id == "timenet/hello-world-test-fixture"
        assert reader.metadata.parents == {"full_release": DatasetRef.parse("timenet/hello-world@1.0.0")}
        assert reader.read_task_table().num_rows == 2
    snapshot_dir = snapshots.tests_dir / "prompt_snapshots"
    assert sorted(path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*")) == sorted(
        f"{renderer_name}/{task_id}" for renderer_name in SNAPSHOT_RENDERERS for task_id in (1, 5)
    )
    prompt = (snapshot_dir / _RENDERER_NAME / "5" / "prompt.md").read_text()
    assert prompt.startswith("# Task 5\n")
    assert "`timenet/hello-world@1.0.0`" in prompt
    assert "Task 5." in prompt


def test_fails_and_names_the_build_command_without_a_build(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [1])
    (tmp_path / "registry").mkdir()

    result = runner.invoke(
        build_app,
        [
            "prompt-snapshots",
            str(snapshots.connector_dir),
            "--refresh-fixture",
            "--local-registry",
            str(tmp_path / "registry"),
        ],
        # Wide enough that the error box does not wrap the message.
        env={"COLUMNS": "400"},
    )

    assert result.exit_code != 0
    assert "timenet-build build timenet/hello-world@1.0.0" in result.output


def test_a_failed_run_keeps_the_old_fixture_and_snapshots(tmp_path: Path, monkeypatch):
    snapshots = _hello_world_snapshots(tmp_path, [1])
    registry = _registry_with_a_build(tmp_path)
    arguments = [
        "prompt-snapshots",
        str(snapshots.connector_dir),
        "--refresh-fixture",
        "--local-registry",
        str(registry),
    ]
    assert runner.invoke(build_app, arguments).exit_code == 0
    before = _files(snapshots.tests_dir)
    _list_tasks(snapshots, [5])

    def fail(*arguments, **keywords):
        raise RuntimeError("plotting failed")

    monkeypatch.setattr("timenet_connectors.prompt_snapshots.write_prompt_snapshot", fail)
    assert runner.invoke(build_app, arguments).exit_code != 0

    _list_tasks(snapshots, [1])
    assert _files(snapshots.tests_dir) == before


def test_renders_again_from_the_fixture_without_a_build(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [1])
    registry = _registry_with_a_build(tmp_path)
    assert _run_refresh(snapshots, registry).exit_code == 0
    shutil.rmtree(registry)
    fixture = _files(snapshots.tests_dir / "prompt_fixture")
    prompt = snapshots.tests_dir / "prompt_snapshots" / _RENDERER_NAME / "1" / "prompt.md"
    rendered = prompt.read_bytes()
    prompt.write_text("stale\n")

    result = _run_render(snapshots)

    assert result.exit_code == 0, result.output
    assert prompt.read_bytes() == rendered
    assert _files(snapshots.tests_dir / "prompt_fixture") == fixture


def test_render_fails_and_names_the_flag_without_a_fixture(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [1])

    result = _run_render(snapshots)

    assert isinstance(result.exception, TimeFValidationError)
    assert "--refresh-fixture" in str(result.exception)


def test_render_fails_and_names_the_flag_when_the_listed_tasks_changed(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [1])
    assert _run_refresh(snapshots, _registry_with_a_build(tmp_path)).exit_code == 0
    _list_tasks(snapshots, [1, 5])

    result = _run_render(snapshots)

    assert isinstance(result.exception, TimeFValidationError)
    assert "--refresh-fixture" in str(result.exception)


def test_render_fails_and_names_the_flag_when_the_card_has_a_new_version(tmp_path: Path):
    snapshots = _hello_world_snapshots(tmp_path, [1])
    assert _run_refresh(snapshots, _registry_with_a_build(tmp_path)).exit_code == 0
    card = snapshots.connector_dir / "dataset.yaml"
    card.write_text(card.read_text().replace("dataset_version: 1.0.0", "dataset_version: 1.0.1"))

    result = _run_render(snapshots)

    assert isinstance(result.exception, TimeFValidationError)
    assert "1.0.1" in str(result.exception)
    assert "--refresh-fixture" in str(result.exception)
