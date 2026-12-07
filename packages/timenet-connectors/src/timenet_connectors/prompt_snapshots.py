"""Prompt snapshots of connectors: hand-picked tasks, frozen from a full build, and their rendered prompts.

A connector opts in with ``tests/prompt_snapshots.yaml``, which lists the IDs of a few
representative tasks. ``timenet-build prompt-snapshots --refresh-fixture`` reads those tasks from a
full local build, writes them as a small, self-contained release to ``tests/prompt_fixture/``, and
renders them with each renderer in
:data:`~timenet.testing.SNAPSHOT_RENDERERS` into ``tests/prompt_snapshots/``. Without the flag, the
command renders again from the fixture. A generic test checks the fixture and the snapshots of every
connector that opts in.
"""

from collections.abc import Generator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
import shutil
import tempfile
from typing import Any

import yaml

from timenet.dataset.edit import keep_tasks
from timenet.errors import TimeFValidationError
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.testing import SNAPSHOT_RENDERERS, write_prompt_snapshot
from timenet.types import DatasetMetadata, Task
from timenet.writer import TimeFWriter
from timenet_connectors.discovery import find_card_paths


TASKS_FILE = "prompt_snapshots.yaml"
"""The file in a connector's ``tests/`` folder that lists the task IDs to snapshot."""
FIXTURE_DIR = "prompt_fixture"
"""The folder in a connector's ``tests/`` folder that holds the frozen tasks, as a TimeF release."""
SNAPSHOTS_DIR = "prompt_snapshots"
"""The folder in a connector's ``tests/`` folder that holds a snapshot per renderer and task."""
REFRESH_FLAG = "--refresh-fixture"
"""The flag of ``timenet-build prompt-snapshots`` that freezes the tasks from a full build again."""


@dataclass(frozen=True)
class ConnectorSnapshots:
    """The prompt snapshots of one connector folder: its card, the listed tasks, the fixture and the snapshots."""

    directory: Path
    """The connector folder, which holds ``dataset.yaml`` and ``tests/``."""

    @property
    def name(self) -> str:
        """The dataset ID of the connector, for test IDs and messages."""
        return self.card().dataset_id

    @property
    def tests(self) -> Path:
        """The connector's ``tests/`` folder."""
        return self.directory / "tests"

    def card(self) -> DatasetMetadata:
        """Return the connector's dataset card."""
        return DatasetMetadata.from_yaml(self.directory / "dataset.yaml")

    def task_ids(self) -> list[int]:
        """Return the task IDs that ``tests/prompt_snapshots.yaml`` lists, in its order.

        Raises:
            TimeFValidationError: If the file does not hold a non-empty list ``task_ids`` of distinct integers.
        """
        path = self.tests / TASKS_FILE
        task_ids = self._settings().get("task_ids")
        if (
            not isinstance(task_ids, list)
            or not task_ids
            or not all(isinstance(task_id, int) and not isinstance(task_id, bool) for task_id in task_ids)
            or len(set(task_ids)) != len(task_ids)
        ):
            raise TimeFValidationError(f"{path} must hold a non-empty list 'task_ids' of distinct integers")
        return task_ids

    def _settings(self) -> dict[str, Any]:
        """Return the content of ``tests/prompt_snapshots.yaml``, or an empty dict if it holds no mapping."""
        content = yaml.safe_load((self.tests / TASKS_FILE).read_text(encoding="utf-8"))
        return content if isinstance(content, dict) else {}

    def fixture_release(self) -> Path:
        """Return the folder of the release in ``tests/prompt_fixture/``.

        Raises:
            TimeFValidationError: If the folder does not hold exactly one release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _single_release
        return _single_release(self.tests / FIXTURE_DIR, self)

    @contextmanager
    def open_fixture(self) -> Generator[TimeFReader]:
        """Open the fixture release."""
        with TimeFReader(open_local_version(self.fixture_release())) as reader:
            yield reader


def find_connector_snapshots(datasets_dir: Path) -> list[ConnectorSnapshots]:
    """Return the connectors under ``datasets_dir`` that list tasks for prompt snapshots."""
    return [
        ConnectorSnapshots(card.parent)
        for card in find_card_paths(datasets_dir)
        if (card.parent / "tests" / TASKS_FILE).is_file()
    ]


def refresh_prompt_fixture(snapshots: ConnectorSnapshots, release_dir: Path) -> None:
    """Freeze the listed tasks of a full build into the fixture, and render the snapshots from it.

    Both ``tests/prompt_fixture/`` and ``tests/prompt_snapshots/`` are replaced. The call writes them
    into a staging folder first, so a failure leaves the old ones as they were.

    Args:
        snapshots: The snapshots.
        release_dir: The folder of the full build, such as ``<registry>/<dataset id>/<version>``.
    """
    task_ids = snapshots.task_ids()
    with _staging(snapshots) as staging:
        with TimeFReader(open_local_version(release_dir)) as reader:
            kept = keep_tasks(reader.read(), task_ids)
            # A compact control.duckdb takes about 300 KB instead of about 4.5 MB.
            with TimeFWriter(
                staging / FIXTURE_DIR, kept, self_contained=True, optimize_for_small_release=True
            ) as writer:
                writer.write()
        _render(snapshots, _single_release(staging / FIXTURE_DIR, snapshots), staging / SNAPSHOTS_DIR)
        _swap_in(staging, snapshots, (FIXTURE_DIR, SNAPSHOTS_DIR))


def check_prompt_fixture(snapshots: ConnectorSnapshots) -> None:
    """Check that the fixture comes from the card's version and holds exactly the listed tasks.

    Raises:
        TimeFValidationError: If there is no fixture, or it comes from another version than the
            card's, or it holds other tasks than the listed ones. The message names the command that
            refreshes the fixture.
    """
    with snapshots.open_fixture() as reader:
        found_version = reader.metadata.dataset_version
        found_ids = reader.read_task_table().column("task_id").to_pylist()
    hint = f"run `timenet-build prompt-snapshots {snapshots.directory} {REFRESH_FLAG}`"
    card_version = snapshots.card().dataset_version
    if found_version != card_version:
        raise TimeFValidationError(
            f"the prompt fixture of {snapshots.name} comes from {found_version}, but the card is at {card_version}; "
            f"{hint}"
        )
    if sorted(found_ids) != sorted(snapshots.task_ids()):
        raise TimeFValidationError(
            f"the prompt fixture of {snapshots.name} holds tasks {sorted(found_ids)}, but {TASKS_FILE} lists "
            f"{sorted(snapshots.task_ids())}; {hint}"
        )


def render_prompt_snapshots(snapshots: ConnectorSnapshots) -> None:
    """Render the snapshots again from the fixture.

    ``tests/prompt_snapshots/`` is replaced only when every snapshot rendered.

    Raises:
        TimeFValidationError: If there is no fixture, or it comes from another version than the
            card's, or it holds other tasks than the listed ones.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by check_prompt_fixture
    check_prompt_fixture(snapshots)
    release = snapshots.fixture_release()
    with _staging(snapshots) as staging:
        _render(snapshots, release, staging / SNAPSHOTS_DIR)
        _swap_in(staging, snapshots, (SNAPSHOTS_DIR,))


@contextmanager
def _staging(snapshots: ConnectorSnapshots) -> Generator[Path]:
    """Yield a new folder in ``tests/`` for the output of a run, and remove it afterwards."""
    staging = Path(tempfile.mkdtemp(prefix=".prompt-snapshots-", dir=snapshots.tests))
    try:
        yield staging
    finally:
        shutil.rmtree(staging, ignore_errors=True)


def _swap_in(staging: Path, snapshots: ConnectorSnapshots, names: tuple[str, ...]) -> None:
    """Replace each named folder in ``tests/`` with the one in the staging folder."""
    for name in names:
        shutil.rmtree(snapshots.tests / name, ignore_errors=True)
        (staging / name).rename(snapshots.tests / name)


def _render(snapshots: ConnectorSnapshots, release: Path, target: Path) -> None:
    """Write a snapshot per listed task and snapshot renderer, from the release, into ``target``."""
    task_ids = snapshots.task_ids()
    with TimeFReader(open_local_version(release)) as reader:
        label = f"{reader.metadata.dataset_id}@{reader.metadata.dataset_version}"
        tasks = reader.get_many(Task, task_ids, load=LoadPlan.ALL_EAGER)
        for key, renderer in SNAPSHOT_RENDERERS.items():
            for task_id, task in zip(task_ids, tasks, strict=True):
                directory = target / key / str(task_id)
                write_prompt_snapshot(task, renderer, directory, dataset=label)


def _single_release(folder: Path, snapshots: ConnectorSnapshots) -> Path:
    """Return the one release under ``folder``.

    Raises:
        TimeFValidationError: If the folder does not hold exactly one release.
    """
    manifests = sorted(folder.glob("**/manifest.json"))
    if len(manifests) != 1:
        raise TimeFValidationError(
            f"{folder} must hold exactly one release, found {len(manifests)}; run "
            f"`timenet-build prompt-snapshots {snapshots.directory} {REFRESH_FLAG}`"
        )
    return manifests[0].parent
