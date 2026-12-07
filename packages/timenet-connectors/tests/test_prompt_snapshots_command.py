from pathlib import Path
import shutil

from typer.testing import CliRunner

from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import make_dataset
from timenet.writer import TimeFWriter
from timenet_connectors.builder.cli import app as build_app
from timenet_connectors.discovery import connector_dir
from timenet_connectors.prompt_snapshots import SnapshotConnector


runner = CliRunner()


def _connector(tmp_path: Path, task_ids: list[int]) -> SnapshotConnector:
    """A connector folder with the hello-world card, which matches the dataset of make_dataset()."""
    directory = tmp_path / "connector"
    (directory / "tests").mkdir(parents=True)
    shutil.copy(connector_dir("timenet/hello-world") / "dataset.yaml", directory / "dataset.yaml")
    (directory / "tests" / "prompt_snapshots.yaml").write_text(f"task_ids: {task_ids}\n")
    return SnapshotConnector(directory)


def _registry(tmp_path: Path) -> Path:
    registry = tmp_path / "registry"
    dataset = make_dataset()
    dataset.derive_schema()
    with TimeFWriter(registry, dataset) as writer:
        writer.write()
    return registry


def test_extracts_the_fixture_and_writes_the_snapshots(tmp_path: Path):
    connector = _connector(tmp_path, [5, 1])
    registry = _registry(tmp_path)

    result = runner.invoke(build_app, ["prompt-snapshots", str(connector.directory), "--local-registry", str(registry)])

    assert result.exit_code == 0, result.output
    shutil.rmtree(registry)
    with TimeFReader(open_local_version(connector.fixture_release())) as reader:
        assert reader.read_task_table().column("task_id").to_pylist() == [1, 5]
    snapshots = connector.tests / "prompt_snapshots"
    assert sorted(path.relative_to(snapshots).as_posix() for path in snapshots.glob("*/*")) == [
        "basic/1",
        "basic/5",
    ]
    assert (
        (snapshots / "basic" / "5" / "prompt.md")
        .read_text()
        .startswith("# Task 5\n\n`timenet/hello-world@1.0.0` · `BasicPromptRenderer(shuffle_options=False)`\n")
    )


def test_fails_and_names_the_build_command_without_a_build(tmp_path: Path):
    connector = _connector(tmp_path, [1])
    (tmp_path / "registry").mkdir()

    result = runner.invoke(
        build_app,
        ["prompt-snapshots", str(connector.directory), "--local-registry", str(tmp_path / "registry")],
        # Wide enough that the error box does not wrap the message.
        env={"COLUMNS": "400"},
    )

    assert result.exit_code != 0
    assert "timenet-build build timenet/hello-world@1.0.0" in result.output


def test_a_failed_run_keeps_the_old_fixture_and_snapshots(tmp_path: Path, monkeypatch):
    connector = _connector(tmp_path, [1])
    registry = _registry(tmp_path)
    arguments = ["prompt-snapshots", str(connector.directory), "--local-registry", str(registry)]
    assert runner.invoke(build_app, arguments).exit_code == 0
    before = sorted(path.relative_to(connector.tests).as_posix() for path in connector.tests.rglob("*"))
    (connector.tests / "prompt_snapshots.yaml").write_text("task_ids: [5]\n")

    def fail(*arguments, **keywords):
        raise RuntimeError("plotting failed")

    monkeypatch.setattr("timenet_connectors.prompt_snapshots.write_prompt_snapshot", fail)
    assert runner.invoke(build_app, arguments).exit_code != 0

    after = sorted(path.relative_to(connector.tests).as_posix() for path in connector.tests.rglob("*"))
    assert after == before
