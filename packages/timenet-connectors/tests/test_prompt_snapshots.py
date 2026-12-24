from pathlib import Path
import shutil

import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import BasicPromptRenderer
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import make_dataset
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter
from timenet_connectors.discovery import connector_dir
from timenet_connectors.prompt_snapshots import PromptSnapshot, assert_connector_prompt_snapshots


_RENDERER_NAME = "verbose"
"""The snapshot folder of the default renderer."""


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
        f"{_RENDERER_NAME}/{task_id}" for task_id in (1, 5)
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


class _ShortQAPromptRenderer(BasicPromptRenderer):
    pass


def test_each_snapshot_goes_into_the_folder_of_its_renderer_class(tmp_path: Path):
    directory = _hello_world_connector(tmp_path)
    prompt_snapshots = [
        PromptSnapshot(1, "Verbose."),
        PromptSnapshot(1, "Basic.", BasicPromptRenderer()),
        PromptSnapshot(1, "Basic without options.", BasicPromptRenderer(show_options=False)),
        PromptSnapshot(5, "Short QA.", _ShortQAPromptRenderer()),
    ]
    assert_connector_prompt_snapshots(
        directory, prompt_snapshots, update=False, refresh_from=_registry_with_a_build(tmp_path)
    )

    snapshot_dir = directory / "tests" / "prompt_snapshots"
    assert sorted(path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*")) == [
        "basic/1",
        "basic/1_02",
        "short_qa/5",
        "verbose/1",
    ]
    assert "show_options=False" in (snapshot_dir / "basic" / "1_02" / "prompt.md").read_text()
    assert_connector_prompt_snapshots(directory, prompt_snapshots, update=False, refresh_from=None)
    with pytest.raises(AssertionError, match=r"'basic/1', 'basic/1_02'"):
        assert_connector_prompt_snapshots(
            directory, prompt_snapshots[:1] + prompt_snapshots[3:], update=False, refresh_from=None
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


def test_record_snapshot_keeps_the_whole_record_without_creating_a_task(tmp_path: Path):
    directory = _hello_world_connector(tmp_path)
    registry = _registry_with_a_build(tmp_path)
    selection = {2: "Inspect the second recording."}
    assert_connector_prompt_snapshots(directory, selection, update=False, refresh_from=registry, records=True)
    fixture = next((directory / "tests" / "prompt_fixture").glob("**/manifest.json")).parent
    with TimeFReader(open_local_version(fixture)) as reader:
        assert reader.read_task_table().num_rows == 0
        [record] = reader.read().records
        original = make_dataset().records[1]
        assert [s.to_arrow() for s in record.walk_signals()] == [s.to_arrow() for s in original.walk_signals()]
    folder = directory / "tests" / "prompt_snapshots" / _RENDERER_NAME / "2"
    prompt = (folder / "prompt.md").read_text()
    assert prompt.startswith("# Record 2\n")
    assert "## Target" not in prompt
    assert any(folder.glob("*.svg"))
    shutil.rmtree(registry)
    assert_connector_prompt_snapshots(directory, selection, update=False, refresh_from=None, records=True)


def test_record_snapshots_reject_entries_that_name_tasks(tmp_path: Path):
    directory = _hello_world_connector(tmp_path)
    entries = [PromptSnapshot(task_id=2, description="Inspect the second recording.")]
    with pytest.raises(TimeFValidationError, match="must be a mapping from record ID"):
        assert_connector_prompt_snapshots(directory, entries, update=False, refresh_from=None, records=True)
