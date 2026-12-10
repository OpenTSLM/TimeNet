"""Prompt snapshots of connectors: hand-picked tasks, frozen from a full build, and their rendered prompts.

A connector opts in with a test in ``tests/test_prompt_snapshots.py`` that lists the IDs of a few representative
tasks and passes them to the ``check_prompt_snapshots`` fixture of :mod:`timenet_connectors.pytest_plugin`. With ``pytest --refresh-prompt-fixture``, the test reads
those tasks from the connector's full build in the local registry and writes them as a small, self-contained release
to ``tests/prompt_fixture/``. Every run checks that the fixture is current, and compares the prompts that each
renderer in :data:`~timenet.testing.SNAPSHOT_RENDERERS` renders with the snapshots that syrupy stores in
``tests/__snapshots__/``.
"""

from collections.abc import Generator, Sequence
from contextlib import contextmanager
from pathlib import Path
import shutil
import tempfile
from typing import TYPE_CHECKING

from timenet.dataset.edit import keep_tasks
from timenet.errors import TimeFValidationError
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.registry._paths import release_dir  # ruff: ignore[import-private-name]
from timenet.testing import SNAPSHOT_RENDERERS, assert_prompt_snapshot
from timenet.types import DatasetMetadata, Task
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter


if TYPE_CHECKING:
    from syrupy.assertion import SnapshotAssertion


FIXTURE_DIR = "prompt_fixture"
"""The folder in a connector's ``tests/`` folder that holds the frozen tasks, as a TimeF release."""
REFRESH_FLAG = "--refresh-prompt-fixture"
"""The pytest flag that freezes the listed tasks from a full build again."""


def assert_connector_prompt_snapshots(
    connector_dir: Path,
    task_ids: Sequence[int],
    snapshot: "SnapshotAssertion",
    *,
    refresh_from: Path | None,
) -> None:
    """Check the prompt fixture of a connector, and the snapshot of each listed task with each snapshot renderer.

    The fixture must come from the card's version and hold exactly the listed tasks. Each snapshot is named
    ``<renderer>-<task id>``, such as ``verbose-12``. The check compares every snapshot before it fails, so the
    message names each difference. In a test, the ``check_prompt_snapshots`` fixture calls this function.

    Args:
        connector_dir: The connector folder, which holds ``dataset.yaml`` and ``tests/``.
        task_ids: The IDs of the tasks to snapshot, in the order of the snapshots.
        snapshot: The ``snapshot`` fixture of syrupy.
        refresh_from: The local registry with a full build of the card's version, to freeze the listed tasks
            from into a new fixture first, or ``None`` to use the committed fixture. The
            ``prompt_fixture_registry`` fixture gives the registry under ``--refresh-prompt-fixture``.

    Raises:
        TimeFValidationError: If ``task_ids`` is empty or repeats an ID, if ``refresh_from`` holds no build of the
            card's version, or if the fixture is missing, comes from another version, or holds other tasks.
        AssertionError: If a snapshot differs from the stored one, or is not stored yet.
    """
    if not task_ids or len(set(task_ids)) != len(task_ids):
        raise TimeFValidationError(f"the prompt snapshot task IDs must be distinct and not empty, got {list(task_ids)}")
    card = DatasetMetadata.from_yaml(connector_dir / "dataset.yaml")
    fixture_dir = connector_dir / "tests" / FIXTURE_DIR
    if refresh_from is not None:
        _refresh_fixture(card, task_ids, refresh_from, fixture_dir)
    with TimeFReader(open_local_version(_only_release_dir(fixture_dir, connector_dir))) as reader:
        _check_fixture(reader, card, task_ids, connector_dir)
        dataset_label = f"{reader.metadata.dataset_id}@{reader.metadata.dataset_version}"
        tasks = reader.get_many(Task, list(task_ids), load=LoadPlan.ALL_EAGER)
        failures = []
        for renderer_name, renderer in SNAPSHOT_RENDERERS.items():
            for task_id, task in zip(task_ids, tasks, strict=True):
                try:
                    assert_prompt_snapshot(
                        task, renderer, snapshot, name=f"{renderer_name}-{task_id}", dataset=dataset_label
                    )
                except AssertionError as failure:
                    failures.append(str(failure))
    if failures:
        raise AssertionError("\n\n".join(failures))


def _refresh_fixture(card: DatasetMetadata, task_ids: Sequence[int], registry: Path, fixture_dir: Path) -> None:
    """Freeze the listed tasks of the card's build in the registry into a new fixture.

    The call writes the fixture into a staging folder first, so a failure leaves the old one as it was.

    Raises:
        TimeFValidationError: If the registry holds no build of the card's version.
    """
    release = release_dir(registry, DatasetRef(dataset_id=card.dataset_id, version=card.dataset_version))
    if not (release / "manifest.json").is_file():
        raise TimeFValidationError(
            f"the local registry {registry} holds no build of {card.dataset_id}@{card.dataset_version}; run "
            f"`timenet-build build {card.dataset_id}@{card.dataset_version}` first"
        )
    with _staging_folder(fixture_dir.parent) as staging:
        with TimeFReader(open_local_version(release)) as reader:
            kept = keep_tasks(reader.read(), list(task_ids))
            # A compact control.duckdb takes about 300 KB instead of about 4.5 MB.
            with TimeFWriter(staging, kept, self_contained=True, optimize_for_small_release=True) as writer:
                writer.write()
        shutil.rmtree(fixture_dir, ignore_errors=True)
        staging.rename(fixture_dir)


def _check_fixture(reader: TimeFReader, card: DatasetMetadata, task_ids: Sequence[int], connector_dir: Path) -> None:
    """Check that the fixture comes from the card's version and holds exactly the listed tasks.

    Raises:
        TimeFValidationError: If the fixture comes from another version than the card's, or holds other tasks than
            the listed ones. The message names the flag that refreshes the fixture.
    """
    fixture_version = reader.metadata.dataset_version
    fixture_task_ids = reader.read_task_table().column("task_id").to_pylist()
    hint = _refresh_hint(connector_dir)
    if fixture_version != card.dataset_version:
        raise TimeFValidationError(
            f"the prompt fixture of {card.dataset_id} comes from {fixture_version}, but the card is at "
            f"{card.dataset_version}; {hint}"
        )
    if sorted(fixture_task_ids) != sorted(task_ids):
        raise TimeFValidationError(
            f"the prompt fixture of {card.dataset_id} holds tasks {sorted(fixture_task_ids)}, but the test lists "
            f"{sorted(task_ids)}; {hint}"
        )


@contextmanager
def _staging_folder(tests_dir: Path) -> Generator[Path]:
    """Yield a path in ``tests/`` for a new fixture, and remove what is left there afterwards."""
    parent = Path(tempfile.mkdtemp(prefix=".prompt-fixture-", dir=tests_dir))
    try:
        yield parent / FIXTURE_DIR
    finally:
        shutil.rmtree(parent, ignore_errors=True)


def _refresh_hint(connector_dir: Path) -> str:
    """Return the instruction to freeze the fixture again, for an error message."""
    return f"run `pytest {connector_dir / 'tests' / 'test_prompt_snapshots.py'} {REFRESH_FLAG} --snapshot-update`"


def _only_release_dir(folder: Path, connector_dir: Path) -> Path:
    """Return the folder of the one release under ``folder``.

    Raises:
        TimeFValidationError: If the folder does not hold exactly one release.
    """
    manifests = sorted(folder.glob("**/manifest.json"))
    if len(manifests) != 1:
        raise TimeFValidationError(
            f"{folder} must hold exactly one release, found {len(manifests)}; {_refresh_hint(connector_dir)}"
        )
    return manifests[0].parent
