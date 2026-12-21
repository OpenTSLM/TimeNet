from pathlib import Path
import shutil

import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import BasicPromptRenderer
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import SNAPSHOT_RENDERERS, make_dataset
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter
from timenet_connectors.discovery import connector_dir
from timenet_connectors.prompt_snapshots import assert_connector_prompt_snapshots


_RENDERER_NAME = next(iter(SNAPSHOT_RENDERERS))
"""The folder of one snapshot renderer, whichever renderers SNAPSHOT_RENDERERS holds."""


def _described(task_ids: list[int]) -> dict[int, str]:
    return {task_id: f"Task {task_id}." for task_id in task_ids}


def _hello_world_connector(tmp_path: Path) -> Path:
    """A connector folder with the hello-world card, which matches the dataset of make_dataset()."""
    directory = tmp_path / "connector"
    (directory / "tests").mkdir(parents=True)
    shutil.copy(connector_dir("timenet/hello-world") / "dataset.yaml", directory / "dataset.yaml")
    return directory


def _registry_with_a_build(tmp_path: Path) -> Path:
    registry = tmp_path / "registry"
    dataset = make_dataset()
    dataset.derive_schema()
    with TimeFWriter(registry, dataset) as writer:
        writer.write()
    return registry


def _refreshed_connector(tmp_path: Path, task_ids: list[int]) -> Path:
    directory = _hello_world_connector(tmp_path)
    assert_connector_prompt_snapshots(
        directory, _described(task_ids), update=False, refresh_from=_registry_with_a_build(tmp_path)
    )
    return directory


def _check(directory: Path, task_ids: list[int], *, update: bool = False) -> None:
    assert_connector_prompt_snapshots(directory, _described(task_ids), update=update, refresh_from=None)


def _files(directory: Path) -> dict[str, bytes]:
    return {
        path.relative_to(directory).as_posix(): path.read_bytes() for path in directory.rglob("*") if path.is_file()
    }


def test_a_refresh_imports_the_fixture_from_the_release_and_writes_the_snapshots(tmp_path: Path):
    directory = _refreshed_connector(tmp_path, [5, 1])

    shutil.rmtree(tmp_path / "registry")
    fixture = next((directory / "tests" / "prompt_fixture").glob("**/manifest.json")).parent
    with TimeFReader(open_local_version(fixture)) as reader:
        assert reader.metadata.dataset_id == "timenet/hello-world-test-fixture"
        assert reader.metadata.parents == {"full_release": DatasetRef.parse("timenet/hello-world@1.0.0")}
        assert reader.read_task_table().num_rows == 2
    snapshot_dir = directory / "tests" / "prompt_snapshots"
    assert sorted(path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*")) == sorted(
        f"{renderer_name}/{task_id}" for renderer_name in SNAPSHOT_RENDERERS for task_id in (1, 5)
    )
    prompt = (snapshot_dir / _RENDERER_NAME / "5" / "prompt.md").read_text()
    assert prompt.startswith("# Task 5\n")
    assert "`timenet/hello-world@1.0.0`" in prompt
    assert "Task 5." in prompt
    _check(directory, [5, 1])


def test_the_fixture_keeps_only_the_values_that_its_tasks_cover(tmp_path: Path):
    # Task 5 classifies 0.25 s of Signal a, so the fixture keeps 4 of its values.
    directory = _refreshed_connector(tmp_path, [5])

    fixture = next((directory / "tests" / "prompt_fixture").glob("**/manifest.json")).parent
    with TimeFReader(open_local_version(fixture)) as reader:
        [record] = reader.read().records
        present = {signal.name: signal.n_values - signal.to_arrow().null_count for signal in record.signals}
    assert present == {"a": 4}


def test_a_refresh_names_the_build_command_without_a_build(tmp_path: Path):
    (tmp_path / "registry").mkdir()

    with pytest.raises(TimeFValidationError, match=r"timenet-build build timenet/hello-world@1\.0\.0"):
        assert_connector_prompt_snapshots(
            _hello_world_connector(tmp_path), _described([1]), update=False, refresh_from=tmp_path / "registry"
        )


def test_a_failed_refresh_keeps_the_old_fixture_and_snapshots(tmp_path: Path, monkeypatch):
    directory = _refreshed_connector(tmp_path, [1])
    before = _files(directory / "tests")

    def fail(*arguments, **keywords):
        raise RuntimeError("plotting failed")

    monkeypatch.setattr("timenet_connectors.prompt_snapshots.write_prompt_snapshot", fail)
    with pytest.raises(RuntimeError, match="plotting failed"):
        assert_connector_prompt_snapshots(directory, _described([5]), update=False, refresh_from=tmp_path / "registry")

    assert _files(directory / "tests") == before


def test_an_update_renders_again_from_the_fixture_and_removes_unlisted_snapshots(tmp_path: Path):
    directory = _refreshed_connector(tmp_path, [1])
    shutil.rmtree(tmp_path / "registry")
    fixture = _files(directory / "tests" / "prompt_fixture")
    snapshot_dir = directory / "tests" / "prompt_snapshots"
    prompt = snapshot_dir / _RENDERER_NAME / "1" / "prompt.md"
    rendered = prompt.read_bytes()
    prompt.write_text("stale\n")
    shutil.copytree(snapshot_dir / _RENDERER_NAME / "1", snapshot_dir / _RENDERER_NAME / "9")

    _check(directory, [1], update=True)

    assert prompt.read_bytes() == rendered
    assert not (snapshot_dir / _RENDERER_NAME / "9").exists()
    assert _files(directory / "tests" / "prompt_fixture") == fixture


def test_a_check_names_every_changed_task_and_every_unlisted_snapshot(tmp_path: Path):
    directory = _refreshed_connector(tmp_path, [1, 5])
    snapshot_dir = directory / "tests" / "prompt_snapshots" / _RENDERER_NAME
    for task_id in ("1", "5"):
        (snapshot_dir / task_id / "prompt.md").write_text("stale\n")
    shutil.copytree(snapshot_dir / "1", snapshot_dir / "9")

    with pytest.raises(AssertionError) as failure:
        _check(directory, [1, 5])

    message = str(failure.value)
    assert f"{_RENDERER_NAME}/1/prompt.md differs" in message
    assert f"{_RENDERER_NAME}/5/prompt.md differs" in message
    assert f"'{_RENDERER_NAME}/9'" in message
    assert "--update-prompt-snapshots" in message


def test_a_check_names_the_refresh_flag_without_a_fixture(tmp_path: Path):
    with pytest.raises(TimeFValidationError, match="--refresh-prompt-fixture"):
        _check(_hello_world_connector(tmp_path), [1])


def test_a_check_names_the_refresh_flag_when_the_listed_tasks_changed(tmp_path: Path):
    directory = _refreshed_connector(tmp_path, [1])

    with pytest.raises(TimeFValidationError, match="--refresh-prompt-fixture"):
        _check(directory, [1, 5])


def test_a_check_names_the_refresh_flag_when_the_card_has_a_new_version(tmp_path: Path):
    directory = _refreshed_connector(tmp_path, [1])
    card = directory / "dataset.yaml"
    card.write_text(card.read_text().replace("dataset_version: 1.0.0", "dataset_version: 1.0.1"))

    with pytest.raises(TimeFValidationError, match=r"(?s)1\.0\.1.*--refresh-prompt-fixture"):
        _check(directory, [1])


@pytest.mark.parametrize(
    ("descriptions", "message"),
    [pytest.param({}, "lists no task", id="no-task"), pytest.param({1: " "}, "need a description", id="blank")],
)
def test_the_listed_tasks_need_a_description(tmp_path: Path, descriptions: dict[int, str], message: str):
    with pytest.raises(TimeFValidationError, match=message):
        assert_connector_prompt_snapshots(
            _hello_world_connector(tmp_path), descriptions, update=False, refresh_from=None
        )


def test_extra_renderers_get_snapshot_folders_next_to_the_built_in_ones(tmp_path: Path):
    directory = _hello_world_connector(tmp_path)
    renderers = {"basic": BasicPromptRenderer()}
    assert_connector_prompt_snapshots(
        directory, _described([1]), update=False, refresh_from=_registry_with_a_build(tmp_path), renderers=renderers
    )

    snapshot_dir = directory / "tests" / "prompt_snapshots"
    assert sorted(path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*")) == sorted(
        [*(f"{renderer_name}/1" for renderer_name in SNAPSHOT_RENDERERS), "basic/1"]
    )
    assert "`BasicPromptRenderer(" in (snapshot_dir / "basic" / "1" / "prompt.md").read_text()
    assert_connector_prompt_snapshots(directory, _described([1]), update=False, refresh_from=None, renderers=renderers)
    with pytest.raises(AssertionError, match="'basic/1'"):
        _check(directory, [1])


@pytest.mark.parametrize(
    ("name", "message"),
    [
        pytest.param(_RENDERER_NAME, "built-in", id="built-in-name"),
        pytest.param("basic/short", "folder name", id="path"),
        pytest.param("..", "folder name", id="parent-folder"),
    ],
)
def test_an_extra_renderer_needs_a_folder_name_of_its_own(tmp_path: Path, name: str, message: str):
    with pytest.raises(TimeFValidationError, match=message):
        assert_connector_prompt_snapshots(
            _hello_world_connector(tmp_path),
            _described([1]),
            update=False,
            refresh_from=None,
            renderers={name: BasicPromptRenderer()},
        )


def test_the_plugin_refreshes_and_checks_a_connector_outside_the_repository(
    pytester: pytest.Pytester, tmp_path: Path, monkeypatch
):
    tests = pytester.path / "connector" / "tests"
    tests.mkdir(parents=True)
    shutil.copy(connector_dir("timenet/hello-world") / "dataset.yaml", tests.parent / "dataset.yaml")
    (tests / "test_prompt_snapshots.py").write_text(
        "def test_prompt_snapshots(check_prompt_snapshots):\n    check_prompt_snapshots({1: 'Task 1.'})\n"
    )
    monkeypatch.setenv("TIMENET_LOCAL_REGISTRY", str(_registry_with_a_build(tmp_path)))

    pytester.runpytest_subprocess("--refresh-prompt-fixture").assert_outcomes(passed=1)
    (tests / "prompt_snapshots" / _RENDERER_NAME / "1" / "prompt.md").write_text("stale\n")
    pytester.runpytest_subprocess().assert_outcomes(failed=1)
    pytester.runpytest_subprocess("--update-prompt-snapshots").assert_outcomes(passed=1)
    pytester.runpytest_subprocess().assert_outcomes(passed=1)
