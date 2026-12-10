from pathlib import Path
import shutil

import pytest
from syrupy.assertion import SnapshotAssertion

from timenet.dataset.edit import keep_tasks
from timenet.errors import TimeFValidationError
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.testing import make_dataset
from timenet.writer import TimeFWriter
from timenet_connectors.discovery import connector_dir
from timenet_connectors.prompt_snapshots import assert_connector_prompt_snapshots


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


def _connector_with_a_fixture(tmp_path: Path, task_ids: list[int]) -> Path:
    directory = _hello_world_connector(tmp_path)
    fixture = keep_tasks(make_dataset(), task_ids)
    with TimeFWriter(directory / "tests" / "prompt_fixture", fixture, self_contained=True) as writer:
        writer.write()
    return directory


def _files(directory: Path) -> dict[str, bytes]:
    return {
        path.relative_to(directory).as_posix(): path.read_bytes() for path in directory.rglob("*") if path.is_file()
    }


def test_a_refresh_freezes_the_listed_tasks_and_checks_their_snapshots(tmp_path: Path, snapshot: SnapshotAssertion):
    directory = _hello_world_connector(tmp_path)
    registry = _registry_with_a_build(tmp_path)

    assert_connector_prompt_snapshots(directory, [5, 1], snapshot, refresh_from=registry)

    shutil.rmtree(registry)
    fixture = next((directory / "tests" / "prompt_fixture").glob("**/manifest.json")).parent
    with TimeFReader(open_local_version(fixture)) as reader:
        assert reader.read_task_table().column("task_id").to_pylist() == [1, 5]
    assert_connector_prompt_snapshots(directory, [5, 1], snapshot, refresh_from=None)


def test_a_refresh_names_the_build_command_without_a_build(tmp_path: Path, snapshot: SnapshotAssertion):
    directory = _hello_world_connector(tmp_path)
    (tmp_path / "registry").mkdir()

    with pytest.raises(TimeFValidationError, match=r"timenet-build build timenet/hello-world@1\.0\.0"):
        assert_connector_prompt_snapshots(directory, [1], snapshot, refresh_from=tmp_path / "registry")


def test_a_failed_refresh_keeps_the_old_fixture(tmp_path: Path, snapshot: SnapshotAssertion, monkeypatch):
    directory = _connector_with_a_fixture(tmp_path, [1])
    registry = _registry_with_a_build(tmp_path)
    before = _files(directory)

    def fail(*arguments, **keywords):
        raise RuntimeError("the write failed")

    monkeypatch.setattr(TimeFWriter, "write", fail)
    with pytest.raises(RuntimeError, match="the write failed"):
        assert_connector_prompt_snapshots(directory, [5], snapshot, refresh_from=registry)

    assert _files(directory) == before


@pytest.mark.parametrize("task_ids", [pytest.param([], id="empty"), pytest.param([1, 1], id="repeated")])
def test_the_task_ids_must_be_distinct_and_not_empty(tmp_path: Path, snapshot: SnapshotAssertion, task_ids):
    with pytest.raises(TimeFValidationError, match="distinct and not empty"):
        assert_connector_prompt_snapshots(_hello_world_connector(tmp_path), task_ids, snapshot, refresh_from=None)


def test_a_missing_fixture_names_the_refresh_flag(tmp_path: Path, snapshot: SnapshotAssertion):
    with pytest.raises(TimeFValidationError, match="--refresh-prompt-fixture"):
        assert_connector_prompt_snapshots(_hello_world_connector(tmp_path), [1], snapshot, refresh_from=None)


def test_a_fixture_with_other_tasks_names_the_refresh_flag(tmp_path: Path, snapshot: SnapshotAssertion):
    directory = _connector_with_a_fixture(tmp_path, [1])

    with pytest.raises(TimeFValidationError, match=r"holds tasks \[1\], but the test lists \[1, 5\].*--refresh"):
        assert_connector_prompt_snapshots(directory, [1, 5], snapshot, refresh_from=None)


def test_a_fixture_from_an_older_version_names_the_refresh_flag(tmp_path: Path, snapshot: SnapshotAssertion):
    directory = _connector_with_a_fixture(tmp_path, [1])
    card = directory / "dataset.yaml"
    card.write_text(card.read_text().replace("dataset_version: 1.0.0", "dataset_version: 1.0.1"))

    with pytest.raises(TimeFValidationError, match=r"card is at 1\.0\.1.*--refresh-prompt-fixture"):
        assert_connector_prompt_snapshots(directory, [1], snapshot, refresh_from=None)


_REGISTRY_TEST = """
from pathlib import Path


def test_registry(prompt_fixture_registry, expected_registry):
    assert prompt_fixture_registry == expected_registry
"""


@pytest.mark.parametrize("refresh", [True, False])
def test_the_refresh_flag_gives_the_local_registry(pytester: pytest.Pytester, monkeypatch, refresh: bool):
    monkeypatch.setenv("TIMENET_LOCAL_REGISTRY", str(pytester.path / "registry"))
    expected = repr(pytester.path / "registry") if refresh else "None"
    pytester.makeconftest(
        f"import pytest\nfrom pathlib import PosixPath, WindowsPath\n\n@pytest.fixture\ndef expected_registry():\n"
        f"    return {expected}\n"
    )
    pytester.makepyfile(test_registry=_REGISTRY_TEST)

    result = pytester.runpytest(*(["--refresh-prompt-fixture"] if refresh else []))

    result.assert_outcomes(passed=1)
